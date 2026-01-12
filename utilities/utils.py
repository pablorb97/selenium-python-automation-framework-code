import inspect
import logging

import softest


class Utils(softest.TestCase):
    def assertListItemText(self, list_1, value):
        for item in list_1:
            print("The text is: " + item.text)
            self.soft_assert(self.assertEqual, item.text, value)
            if item.text == value:

                print ("test passed")

            else:
                print("test failed")
        self.assert_all()

    def custom_logger(logLevel=logging.DEBUG):
        # Set class/method name from where its called
        logger_name = inspect.stack()[1][3]

        # Create logger
        logger = logging.getLogger(logger_name)
        logger.setLevel(logLevel)

        # Create console handler ir file handler and set the log level
        fh = logging.FileHandler('logs/' + 'automation' + '.log', mode='w')

        # create formatter - how you want your logs to be formatted
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # Add formatter to console or file handler
        fh.setFormatter(formatter)

        # Add console handler to logger
        logger.addHandler(fh)

        return logger