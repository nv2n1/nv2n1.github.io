---
title: "kysdk_Disk(3)"
name: "kysdk_disk"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_disk/"
description: "kysdk.Disk – 获取磁盘信息 主要用来获取磁盘的列表，磁盘的扇区数量，每个扇区的字节数，容量，型号、序列号、子分区数量，类型和固件版本信息"
---

<p>kysdk.Disk – 获取磁盘信息 主要用来获取磁盘的列表，磁盘的扇区数量，每个扇区的字节数，容量，型号、序列号、子分区数量，类型和固件版本信息</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getDiskList (self) 获取所有磁盘的列表 def getDiskSectorSize (self, dev_path) 获取磁盘的每个扇区的字节数 def getDiskTotalSizeMiB (self, dev_path) 获取磁盘容量 def getDiskModel (self, dev_path) 获取磁盘型号 def getDiskSerial (self, dev_path) 获取磁盘序列号 def getDiskPartitionNums (self, dev_path) 获取磁盘/分区下的子分区数量 def getDiskType (self, dev_path) 获取磁盘类型 def getDiskVersion (self, dev_path) 获取磁盘固件版本信息 def getDiskSectorNum (self, dev_path) 获取磁盘扇区数量</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取磁盘信息 主要用来获取磁盘的列表，磁盘的扇区数量，每个扇区的字节数，容量，型号、序列号、子分区数量，类型和固件版本信息</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Disk.getDiskList ( self)</h3>
<p>获取所有磁盘的列表</p>
<p><b>Returns</b></p>
<p>磁盘的列表，每个字符串表示一个磁盘的绝对路径</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskModel ( self, dev_path)</h3>
<p>获取磁盘型号</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘型号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskPartitionNums ( self, dev_path)</h3>
<p>获取磁盘/分区下的子分区数量</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>该磁盘/分区下的子分区数量</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskSectorNum ( self, dev_path)</h3>
<p>获取磁盘扇区数量</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>扇区数量</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskSectorSize ( self, dev_path)</h3>
<p>获取磁盘的每个扇区的字节数</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>每个扇区的字节数</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskSerial ( self, dev_path)</h3>
<p>获取磁盘序列号</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘序列号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskTotalSizeMiB ( self, dev_path)</h3>
<p>获取磁盘容量</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘容量，MiB为单位</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskType ( self, dev_path)</h3>
<p>获取磁盘类型</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘类型，固态 or 机械 or 混合</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Disk.getDiskVersion ( self, dev_path)</h3>
<p>获取磁盘固件版本信息</p>
<p><b>Parameters</b></p>
<p><i>dev_path</i> 指定磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>固件版本信息</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
