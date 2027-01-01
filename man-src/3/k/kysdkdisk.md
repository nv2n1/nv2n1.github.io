---
title: "KySdkDisk(3)"
name: "kysdkdisk"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkdisk/"
description: "KySdkDisk – Class for generating D-Bus signals for disk information"
---

<p>KySdkDisk.3</p><h2>NAME</h2>
<p>KySdkDisk - Class for generating D-Bus signals for disk information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>KySdkDisk</b> class is mainly used to generate D-Bus signals for disk list, number of sectors, bytes per sector, capacity, model, serial number, number of sub-partitions, type, and firmware version information.</p>
<p>This class inherits from <b>QObject</b>.</p> <h2>PUBLIC SLOTS</h2>
<p><b>QStringList getDiskList () const</b></p> <p>Get the list of all disks.</p>
<p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>List of disks, each string represents the absolute path of a disk</dd>
</dl> <p><b>unsigned int getDiskSectorSize (const QString diskname) const</b></p> <p>Get the number of bytes per sector of the disk.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>unsigned int</b></dt> 
<dd>Number of bytes per sector</dd>
</dl> <p><b>double getDiskTotalSizeMiB (const QString diskname) const</b></p> <p>Get the disk capacity.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>double</b></dt> 
<dd>Disk capacity in MiB</dd>
</dl> <p><b>QString getDiskModel (const QString diskname) const</b></p> <p>Get the disk model.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Disk model</dd>
</dl> <p><b>QString getDiskSerial (const QString diskname) const</b></p> <p>Get the disk serial number.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Disk serial number</dd>
</dl> <p><b>unsigned int getDiskPartitionNums (const QString diskname) const</b></p> <p>Get the number of sub-partitions under the disk/partition.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>unsigned int</b></dt> 
<dd>Number of sub-partitions under this disk/partition</dd>
</dl> <p><b>QString getDiskType (const QString diskname) const</b></p> <p>Get the disk type.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Disk type, SSD or HDD or Hybrid</dd>
</dl> <p><b>QString getDiskVersion (const QString diskname) const</b></p> <p>Get the disk firmware version information.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Firmware version information</dd>
</dl> <p><b>unsigned long long getDiskSectorNum (const QString diskname) const</b></p> <p>Get the number of disk sectors.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>diskname</b></dt> 
<dd>Specify the disk name, should be an absolute path such as /dev/sda</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>unsigned long long</b></dt> 
<dd>Number of sectors</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<pre>#include &lt;kysdkdbus.h&gt;
#include &lt;QCoreApplication&gt;
int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    KySdkDisk diskInfo;
    
    // Get disk list
    QStringList disks = diskInfo.getDiskList();
    
    // Get information of the first disk
    if (!disks.isEmpty()) {
        QString diskName = disks.first();
        QString model = diskInfo.getDiskModel(diskName);
        double size = diskInfo.getDiskTotalSizeMiB(diskName);
        // ... use other methods
    }
    
    return 0;
}</pre> <h2>SEE ALSO</h2>
<p><b>QObject</b>(3qt5), <b>D-Bus</b>(1), <b>libkyfilewatcher</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
