CODELIB = libflash.a

ALL_CODEOBJS := $(wildcard $(FLASH_VERSION)/object/*.o)
IGNORE_NAMES := Flash.o UNIT_TEST.o
IGNORE_OBJS := $(patsubst %,$(FLASH_VERSION)/object/%, $(IGNORE_NAMES))
CODEOBJS := $(filter-out $(IGNORE_OBJS), $(ALL_CODEOBJS))


all: $(CODELIB) 

clean:
	rm -f *.o *.a *.mod

distclean: clean

$(CODELIB): $(CODEOBJS)
	rm -f $@
	$(AR) -ruv $@ $(CODEOBJS)
	$(RANLIB) $@

