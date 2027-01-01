---
title: "kysdk_Mainboard(3)"
name: "kysdk_mainboard"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_mainboard/"
description: "kysdk.Mainboard – 获取主板信息 主要用来获取主板型号、生产日期、序列号、厂商信息"
---

<p>kysdk.Mainboard – 获取主板信息 主要用来获取主板型号、生产日期、序列号、厂商信息</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getMainboardName (self) 获取主板型号 def getMainboardDate (self) 获取主板生产日期 def getMainboardSerial (self) 获取主板序列号 def getMainboardVendor (self) 获取主板厂商</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取主板信息 主要用来获取主板型号、生产日期、序列号、厂商信息</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Mainboard.getMainboardDate ( self)</h3>
<p>获取主板生产日期</p>
<p><b>Returns</b></p>
<p>主板生产日期</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Mainboard.getMainboardName ( self)</h3>
<p>获取主板型号</p>
<p><b>Returns</b></p>
<p>主板型号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Mainboard.getMainboardSerial ( self)</h3>
<p>获取主板序列号</p>
<p><b>Returns</b></p>
<p>主板序列号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Mainboard.getMainboardVendor ( self)</h3>
<p>获取主板厂商</p>
<p><b>Returns</b></p>
<p>主板厂商名</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
