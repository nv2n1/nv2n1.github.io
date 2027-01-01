---
title: "kysdk_Sysinfo(3)"
name: "kysdk_sysinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_sysinfo/"
description: "kysdk.Sysinfo – 获取操作系统基础信息 主要用来获取操作系统架构信息、操作系统名称、操作系统版本号、操作系统激活状态、操作系统服务序列号、内核版本号、 当前登录用户的用户名（Effect User）、操作系统项目编号名、操作系统项目子编号名、操作系统产品标识码、操作系统宿主机的虚拟机类型、 操作系统宿主机的云平台类型、判断当前镜像系统是否为 专用机 系统、系统版本号/补丁版本号、系统当前显示屏幕,分辨率,系统支持分辨率"
---

<p>kysdk.Sysinfo – 获取操作系统基础信息 主要用来获取操作系统架构信息、操作系统名称、操作系统版本号、操作系统激活状态、操作系统服务序列号、内核版本号、 当前登录用户的用户名（Effect User）、操作系统项目编号名、操作系统项目子编号名、操作系统产品标识码、操作系统宿主机的虚拟机类型、 操作系统宿主机的云平台类型、判断当前镜像系统是否为 专用机 系统、系统版本号/补丁版本号、系统当前显示屏幕,分辨率,系统支持分辨率</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getSystemArchitecture (self) 获取操作系统架构信息 def getSystemName (self) 获取操作系统名称 def getSystemVersion (self, defatul=0) 获取操作系统版本号 def getSystemActivationStatus (self) 获取操作系统激活状态 def getSystemSerialNumber (self) 获取操作系统服务序列号 def getSystemKernelVersion (self) 获取内核版本号 def getSystemEffectUser (self) 获取当前登录用户的用户名（Effect User） def getSystemProjectName (self) 获取操作系统项目编号名 def getSystemProjectSubName (self) 获取操作系统项目子编号名 def getSystemProductFeatures (self) 获取操作系统产品标识码 def getSystemHostVirtType (self) 获取操作系统宿主机的虚拟机类型 def getSystemHostCloudPlatform (self) 获取操作系统宿主机的云平台类型 def getSystemOSVersion (self) 获取系统版本号 def getSystemUpdateVersion (self) 获取补丁版本号 def getSystemIsZYJ (self) 判断当前镜像系统是否为 专用机 系统</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取操作系统基础信息 主要用来获取操作系统架构信息、操作系统名称、操作系统版本号、操作系统激活状态、操作系统服务序列号、内核版本号、 当前登录用户的用户名（Effect User）、操作系统项目编号名、操作系统项目子编号名、操作系统产品标识码、操作系统宿主机的虚拟机类型、 操作系统宿主机的云平台类型、判断当前镜像系统是否为 专用机 系统、系统版本号/补丁版本号、系统当前显示屏幕,分辨率,系统支持分辨率</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Sysinfo.getSystemActivationStatus ( self)</h3>
<p>获取操作系统激活状态</p>
<p><b>Returns</b></p>
<p>2表示已过期；0表示未激活，处于试用期；1表示已激活；-1表示接口内部错误；</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemArchitecture ( self)</h3>
<p>获取操作系统架构信息</p>
<p><b>Returns</b></p>
<p>操作系统架构信息</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemEffectUser ( self)</h3>
<p>获取当前登录用户的用户名（Effect User）</p>
<p><b>Returns</b></p>
<p>当前登录用户的用户名（Effect User）</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemHostCloudPlatform ( self)</h3>
<p>获取操作系统宿主机的云平台类型</p>
<p><b>Returns</b></p>
<p>获取失败返回NULL，获取成功返回一个字符串，字符串内容如下： [none, huawei] 其中 none 表示运行在物理机或未知的云平台环境中；其他字符串代表不同的云平台</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemHostVirtType ( self)</h3>
<p>获取操作系统宿主机的虚拟机类型</p>
<p><b>Returns</b></p>
<p>操作系统宿主机的虚拟机类型，类型如下： [none, qemu, kvm, zvm, vmware, hyper-v, orcale virtualbox, xen, bochs, \ uml, parallels, bhyve, qnx, arcn, openvz, lxc, lxc-libvirt, systemd-nspawn,\ docker, podman, rkt, wsl] 其中 none 表示运行在物理机环境中；其他字符串代表具体的虚拟环境类型</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemIsZYJ ( self)</h3>
<p>判断当前镜像系统是否为 专用机 系统</p>
<p><b>Returns</b></p>
<p>true代表是 false代表不是</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemKernelVersion ( self)</h3>
<p>获取内核版本号</p>
<p><b>Returns</b></p>
<p>内核版本号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemName ( self)</h3>
<p>获取操作系统名称</p>
<p><b>Returns</b></p>
<p>操作系统名称</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemOSVersion ( self)</h3>
<p>获取系统版本号</p>
<p><b>Returns</b></p>
<p>系统版本号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemProductFeatures ( self)</h3>
<p>获取操作系统产品标识码</p>
<p><b>Returns</b></p>
<p>返回标志码 0000 信息异常 0001 仅PC特性 0010 仅平板特性 0011 支持平板与PC特性</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemProjectName ( self)</h3>
<p>获取操作系统项目编号名</p>
<p><b>Returns</b></p>
<p>操作系统项目编号名</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemProjectSubName ( self)</h3>
<p>获取操作系统项目子编号名</p>
<p><b>Returns</b></p>
<p>操作系统项目子编号名</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemSerialNumber ( self)</h3>
<p>获取操作系统服务序列号</p>
<p><b>Returns</b></p>
<p>操作系统服务序列号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemUpdateVersion ( self)</h3>
<p>获取补丁版本号</p>
<p><b>Returns</b></p>
<p>补丁版本号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Sysinfo.getSystemVersion ( self, defatul = 0)</h3>
<p>获取操作系统版本号</p>
<p><b>Parameters</b></p>
<p><i>defatul</i> 0获取简略版本号，1获取详细版本号</p>
<p><b>Returns</b></p>
<p>操作系统版本号</p>
<pre>defatul = 0 获取简略版本号
defatul = 1 获取详细版本号
</pre> <p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
