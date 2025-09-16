from amuse.support.testing.amusetest import TestWithMPI

from amuse.community.flash.interface import FlashInterface, Flash

class FlashInterfaceTests(TestWithMPI):

    def test_echo_int(self):
        instance = FlashInterface()
        result,error = instance.echo_int(12)
        self.assertEquals(error, 0)
        self.assertEquals(result, 12)
        instance.stop()
