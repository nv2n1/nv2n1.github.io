---
title: "fdrawcmd(1)"
name: "fdrawcmd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdrawcmd/"
description: "fdrawcmd – send raw commands to the floppy disk controller"
---

<p>fdrawcmd - send raw commands to the floppy disk controller</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<pre>fdrawcmd [drive=<i>drive</i>] [rate=<i>rate</i>]
[length=<i>length</i>] [repeat=<i>repeat</i>]
[cylinder=<i>physical-cyl</i>] <i>command</i> [<i>parameters</i> ...] [<i>mode</i>]</pre>
<p>fdrawcmd is used to send raw commands to the floppy disk controller, after having selected a given drive. You must have write permission to the selected drive.</p>
<p>When writing to a disk, data is read from stdin; when reading, data is printed to stdout. Diagnostic messages, return values from the controller, and the value of the disk change line after the command are printed to stderr.</p> <h2>Options</h2>
<p>All numbers may be given in octal (0211), decimal (137), or hexadecimal (0x89).</p>
<dl> 
<dt>drive=<i>drive</i> </dt> 
<dd>Selects the drive. The default is drive 0 (`/dev/fd0').</dd> 
<dt>rate=<i>rate</i> </dt> 
<dd>Selects the data transfer rate. Use 0 for high density disks, 1 for double density 5 1/4 disks (or 2 Mbps tapes, if the appropriate rate table is selected), and 2 for double density 3 1/2 disks.</dd> 
<dt>length=<i>length</i> </dt> 
<dd>Describes the length of the transferred data for commands reading from and writing to the disk. The default is to continue until end of file.</dd> 
<dt>repeat=<i>count</i> </dt> 
<dd>Repeat the command <i>count</i> times. This only works correctly for commands which don't do any data transfer.</dd> 
<dt>cylinder=<i>count</i> </dt> 
<dd>Seek to the given cylinder before executing the command</dd> 
<dt><i>command</i> </dt> 
<dd>The name of the command to send. <i>command</i> may be a spelled out name (like read or write), or a number representing the commands floppy disk controller opcode. A named command has already a mode associated with it, whereas for a number the mode parameter should be described using the mode option.</dd> 
<dt><i>parameters</i> </dt> 
<dd>The parameters for the command (optional, not all commands need parameters).</dd> 
<dt><i>mode</i> </dt> 
<dd>Various flags or'ed together describing the properties of the command.</dd>
</dl> <h2>Commands</h2>
<p>The description of the various floppy commands given in this manpage is very sketchy. For more details get the 82078 spec sheet which can be found at:</p>

<pre>http://www-techdoc.intel.com/docs/periph/fd_contr/datasheets/</pre>
<p>Look for the chapter COMMAND SET/DESCRIPTIONS. Older FDCs only support a subset of the commands described therein, but the syntax for the commands that do exist is the same.</p> <h3>Commands available on all FDCs</h3>
<dl> 
<dt>read <i>drvsel cyl head sect szcod spt rw-gap szcod2</i> </dt> 
<dd>Reads <i>length</i> bytes of data from the disk. <i>drvsel</i> is the drive selector. Bit 0 and 1 describe the drive, and bit 2 describes the head. The remaining parameters give the cylinder, head (yes, again), sector, size of the sector (128 * 2 ^ <i>szcod</i>), sectors per track (spt, this is used to switch to the second head when the first side has been read), and size of the read-write gap. <i>szcod2</i> should be 0xff. read returns <i>ST0 ST1 ST2</i> and <i>cyl head sect</i> <i>szcod</i> of the next sector to be read; see `/usr/include/linux/fdreg.h' .</dd>
<dd>N.B. Certain newer floppy disk controllers are buggy, and do not correctly recognize the end of transfer when operating in virtual DMA mode. For these, you need to set spt to the id of the last sector to be read (for example, if you intend to read sectors 2, 3, 4, set spt to 4, even if the disk has more sectors), and set the no-mt flag.</dd></dl>
<dl> 
<dt>write <i>drvsel cyl head sect szcod spt rw-gap szcod2</i> </dt> 
<dd>Analogous to read.</dd> 
<dt>sense <i>drvsel</i> </dt> 
<dd>Returns the third status byte (<i>ST3</i>)</dd> 
<dt>recalibrate <i>drvsel</i> </dt> 
<dd>Recalibrates the drive and returns <i>ST0 ST1</i>.</dd> 
<dt>seek <i>drvsel cyl</i> </dt> 
<dd>Moves the head to <i>cyl</i> and returns <i>ST0 ST1</i>.</dd> 
<dt>specify <i>drvsel spec1 spec2</i> </dt> 
<dd>Specify various parameters to the drive.</dd> 
<dt>format <i>drvsel szcod sect-per-track fmt-gap fmt-fill</i> </dt> 
<dd>Formats the cylinder. The new sectors are filled with <i>fmt-fill</i>. The header information comes from the input, which is made up of <i>cyl head sect szcod</i> quadruples. The <i>szcod</i> parameter from the command line is used to describe the actual size of the sectors, and the <i>szcod</i> from the input is used to write into the header. However, the first write to these sectors will use the header information, and might overwrite the following sectors if the <i>szcod</i> parameter from the command line was too small.</dd> 
<dt>readid <i>drvsel</i> </dt> 
<dd>reads the first sector header that comes and returns <i>ST0 ST1 ST2 </i> and <i>cyl head sect szcod </i> of the encountered header.</dd>
</dl> <h3>Commands available on 82072 and later</h3>
<dl> 
<dt>dumpregs </dt> 
<dd>Prints the contents of the FDCs registers, if supported.</dd>
</dl> <h3>Commands available on 82072A and later</h3>
<dl> 
<dt>configure <i>conf1 conf2 conf3</i> </dt> 
<dd>Configures FIFO operation.</dd>
</dl> <h3>Commands available on 82077 and later</h3>
<dl> 
<dt>version </dt> 
<dd>Echoes 0x90 if the FDC is more recent than 82072A, and 0x80 otherwise</dd> 
<dt>perpendicular <i>rate</i> </dt> 
<dd>Sets the perpendicular mode. Use 0 for normal, 2 for 500kb/s perpendicular, and 3 for 1 Mb/s perpendicular.</dd> 
<dt>seek_out <i>drvsel n</i> </dt> 
<dd>does a relative seek of <i>n</i> cylinders towards cylinder 0.</dd> 
<dt>seek_in  <i>drvsel n</i> </dt> 
<dd>does a relative seek of <i>n</i> cylinders away from cylinder 0.</dd>
</dl> <h3>Commands available on 82077AA and later</h3>
<dl> 
<dt>lock </dt> 
<dd>Locks the FIFO configuration, so that it survives a FDC software reset.</dd> 
<dt>unlock </dt> 
<dd>Unlock the FIFO configuration</dd>
</dl> <h3>Commands available on 82078</h3>
<dl> 
<dt>partid </dt> 
<dd>echoes a byte describing the type of the FDC in the 3 high bits, and the stepping in the three low bits.</dd> 
<dt>powerdown <i>powerconf</i> </dt> 
<dd>configures automatic power down of the FDC. The old configuration is echoed</dd> 
<dt>option <i>iso</i> </dt> 
<dd>enables/disables ISO formats. Odd values of <i>iso</i> enable these formats, whereas even values disable them. ISO formats don't have index headers, and thus allow one to fit slightly more data on a disk.</dd> 
<dt>save </dt> 
<dd>prints out 16 internal registers of the FDC.</dd> 
<dt>restore <i>r1 r2 r3 ... r16</i> </dt> 
<dd>restores the 16 internal registers of the FDC.</dd> 
<dt>format_n_write <i>drvsel szcod sect-per-track fmt-gap fmt-fill</i> </dt> 
<dd>formats the cylinder and writes initial data to it. The input data is made up of a sequence of headers (4 bytes) and data: <i>header1 data1 header2 data2 ... headern datan</i></dd> 
<dt>drivespec <i>dspec1 dspec2 ... specn terminator</i> </dt> 
<dd>chooses rate tables for various drives. Each dspec byte describes one drive. Bits 0 and 1 say which drive is described. Bits 2 and 3 describe the rate table. Only tables 0 and 2 are interesting. Both tables only differ in the meaning of rate 1. For table 0 (the default) rate 0 is 300 kb/s (used for 5 1/4 DD disks), whereas for table 1 it is 2 Mbps (used for fast floppy tape drives). Bit 4 is the precompensation table select bit. It should be set to 0. Bit 5-7 should be zero as well. The <i>terminator</i> byte ends the drivespec command. It is either 0xc0 or 0x80. If it is 0xc0, no result phase follows; if it is 0x80, the current data rate table configuration for the four drives is echoed.</dd>
</dl> <h2>Modes</h2>
<p>The mode option is only needed when you describe the command as a numerical value. Some mode names are also valid command names. They are considered as command name if the command name has not yet been given, and as mode name otherwise.</p>
<p> <br/> If you give a command name followed by explicit modes, both the implicit flags of the command name, and the explicit modes are or'ed together.</p>
<p> <br/> If on the other hand you give a command name preceded by explicit modes, only the explicit modes are or'ed together.</p>
<dl> 
<dt>read </dt> 
<dd>Read data from disk using DMA.</dd> 
<dt>write </dt> 
<dd>Write data to the disk.</dd> 
<dt>intr </dt> 
<dd>Wait for an interrupt.</dd> 
<dt>spin </dt> 
<dd>wait for the disk to spin up</dd> 
<dt>disk </dt> 
<dd>Aborts the operation if no disk is in the drive. This only works if you also chose a physical cylinder to seek to.</dd> 
<dt>no-motor </dt> 
<dd>Don't switch on the drive motor while issuing the command</dd> 
<dt>no-motor-after </dt> 
<dd>Switch off the motor immediately after the command returns.</dd> 
<dt>fm </dt> 
<dd>Uses the FM version of the read, readid, write and format commands.</dd> 
<dt>no-mt </dt> 
<dd>Do not use MT (multitrack) mode for the read, readid and write commands. This is needed on certain broken FDC's which don't recognize end of transfer when running in nodma mode. In order to use these safely, set no-mt, and chose the id of the last sector to be read as sect-per-track.</dd>
</dl>
<p>fdrawcmd opens the device node with the NDELAY flag. This means that the driver should not try to autodetect the disk type (it might not be formatted), and that it should not reset the FDC. If a reset was needed, the command simply fails. If that happens, execute floppycontrol --resetnow 0 , and try again.</p> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
