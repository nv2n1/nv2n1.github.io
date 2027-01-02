---
title: "umps3-mkdev(1)"
name: "umps3-mkdev"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umps3-mkdev/"
description: "umps3-mkdev – The umps3-mkdev device creation utility"
---

<p>umps3-mkdev – The umps3-mkdev device creation utility</p> <h2>SYNOPSIS</h2>
<p>umps3-mkdev -d DISKFILE [DISKOPTIONS]</p><p>umps3-mkdev -f FLASHFILE FILE [FLASHOPTIONS]</p><h2>DESCRIPTION</h2>
<p>The command-line umps3-mkdev utility is used to create the files that represent disk and flash devices.</p>
<dl> 
<dt>DISKS:</dt> 
<dd>Disks in uMPS3 are “direct access” nonvolatile read/write devices. The umps3-mkdev utility allows one to create an empty disk only; this way an OS developer may elect any desired disk data organization.</dd> 
 
<dd>The created <i>DISKFILE</i> represents the entire disk contents, even when empty. Hence this file may be very large. It is recommended to create small disks which can be used to represent a little portion of an otherwise very large disk unit.</dd> 
 
<dd>As with real disks, differing performance statistics result in differing simulated drive performance. E.g. a faster rotation speed results in less latency delay and a smaller sector data occupancy percentage results in shorter read/write times.</dd> 
 
<dd>The default values for all these parameters are shown when entering the umps3-mkdev alone without any parameters.</dd> 
<dt>FLASH DEVICES:</dt> 
<dd>Flash devices in uMPS3 are “random access” nonvolatile read/write devices. A uMPS3 flash device is essentially equivalent to a seek-free one-dimensional disk drive. The umps3-mkdev utility allows one to create both slow flash devices (e.g. USB stick) or fast flash devices (e.g. SSDs). Furthermore, the utility allows one to create both empty flash devices as well as ones preloaded with a specific file.</dd> 
 
<dd>The created <i>FLASHFILE</i> represents the entire device contents, even when empty. Hence this file may be very large. It is recommended to create small flash devices which can be used to represent a little portion of an otherwise very large device.</dd> 
 
<dd>uMPS3 caps the maximum block size for flash devices at 2^24. This translates to a maximum device size of 64GB.</dd> 
 
<dd>As with real flash devices, read operations are faster than write operations. The read speed for uMPS3 flash devices is fixed at 75% of the device write time in microseconds.</dd> 
 
<dd>The default values for all these parameters are shown when entering the umps3-mkdev alone without any parameters.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>instructs the utility to build a disk file image.</dd> 
<dt>-f</dt> 
<dd>instructs the utility to build a flash device file image.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>DISKFILE</dt> 
<dd>is the name of the disk file image to be created.</dd> 
<dt>FLASHFILE</dt> 
<dd>is the name of the flash device file image to be created.</dd> 
<dt>FILE</dt> 
<dd>is the name of the file to be preloaded onto the device beginning with block 0. If one wishes to create an empty flash device but still specify some of the additional parameters, use /dev/null as the <i>FILE</i> argument. To load a flash device with a collection of files, it is recommended to initially create a single .tar file from the collection and then use this single .tar file for this parameter. We recommend the .tar file format due to its simple structure.</dd>
</dl> <h2>DISKOPTIONS</h2>
<p>[<i>CYL</i> [<i>HEAD</i> [<i>SECT</i> [<i>RPM</i> [<i>SEEKT</i> [<i>DATAS</i>]]]]]]</p>
<dl> 
<dt>CYL:</dt> 
<dd>Number of cylinders: [1..65535], default = 32</dd> 
<dt>HEAD:</dt> 
<dd>Number of heads/surfaces: [1..255], default = 2</dd> 
<dt>SECT:</dt> 
<dd>Number of 4KB sectors/tracks: [1..255], default = 8</dd> 
<dt>RPM:</dt> 
<dd>Disk rotations per minute: [360..10800], default = 3600</dd> 
<dt>SEEKT:</dt> 
<dd>Average cylinder to cylinder seek time in microseconds: [1..10000], default = 100</dd> 
<dt>DATAS:</dt> 
<dd>Sector data occupation %: [10%..90%], default = 80%</dd>
</dl> <h2>FLASHOPTIONS</h2>
<p>[<i>BLOCKS</i> [<i>WT</i>]]</p>
<dl> 
<dt>BLOCKS:</dt> 
<dd>Number of blocks: [1..0xFFFFFF], default = 512</dd> 
<dt>WT:</dt> 
<dd>Average write time in microseconds: [1..10000], default = 1000</dd>
</dl> <h2>AUTHOR</h2>
<p>Mauro Morsiani</p>
<p>Mattia Biondi <i>mattiabiondi1@gmail.com</i></p>
<p>Contributors can be listed on GitHub.</p> <h2>BUGS</h2>
<p>Report issues on GitHub: <i>https://github.com/virtualsquare/umps3</i></p> <h2>SEE ALSO</h2>
<p>umps3(1), umps3-elf2umps(1), umps3-objdump(1)</p>
<p>Full documentation at: <i>https://github.com/virtualsquare/umps3</i></p>
<p>Project wiki: <i>https://wiki.virtualsquare.org/#!umps/umps.md</i></p> <h2>COPYRIGHT</h2>
<p>2004, Mauro Morsiani</p>
<p>2020, Mattia Biondi <i>mattiabiondi1@gmail.com</i></p>
