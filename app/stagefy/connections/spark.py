from dataclasses import dataclass, field
from typing import Any, Optional

from pyspark.sql import SparkSession

from ..decorators import set_class_logger


@dataclass
@set_class_logger
class SparkConnection:
    """
    Class responsible for managing the Spark Connection.
    """

    spark: SparkSession = field(init=False, repr=False)
    config: Optional[dict[str, Any]] = None

    def __post_init__(self) -> None:
        """
        Post-initialization method to build the Spark session and set
        configurations.
        """

        self.__create_spark_builder()
        self.__create_spark_session()

    def __create_spark_builder(self) -> None:
        """
        Create the Spark Session builder.
        """

        self.__builder = SparkSession.Builder()

        if not self.config:
            return

        for key, value in self.config.items():
            self.__builder.config(key, value)

    def __create_spark_session(self) -> None:
        """
        Create the Spark Session.
        """

        self.spark = self.__builder.getOrCreate()

        if not self.config:
            return

        for key, value in self.config.items():
            if self.spark.conf.isModifiable(key):
                self.spark.conf.set(key, value)
