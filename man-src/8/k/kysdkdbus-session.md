---
title: "kySdkDbus-session(8)"
name: "kysdkdbus-session"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kysdkdbus-session/"
description: "kysdkresolution – KYLIN SDK Screen Resolution Information Service"
---

<p>kysdkresolution – KYLIN SDK Screen Resolution Information Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdkresolution</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdkresolution</b> is a screen resolution information service in the KYLIN SDK system. This service provides comprehensive display resolution information through D-Bus interface, including current screen resolution and supported system resolutions.</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>Screen Resolution Information</b></dt> 
<dd>Provides current display screen resolution information</dd> 
<dt><b>Supported Resolutions</b></dt> 
<dd>Returns a list of all legal/system-supported resolutions</dd> 
<dt><b>D-Bus Integration</b></dt> 
<dd>Exposes functionality through D-Bus for inter-process communication  </dd>
</dl> <h2>D-BUS INTERFACE</h2>
<p><b>getSysLegalResolution()</b> Returns a QStringList containing all supported/legal screen resolutions for the system. This method retrieves the information using the underlying `kdk_system_get_resolving_power()` function from the system information library.</p>
 <h2>ARCHITECTURE</h2>
<p>The service is implemented as a C++ class `KySdkRest` which inherits from QObject and includes D-Bus interface definitions. The actual resolution data is obtained from the system information library function `kdk_system_get_resolving_power()`.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/kysdkresolution</b></dt> 
<dd>Executable file path  </dd>
</dl> <h2>USAGE</h2>
<p>The service typically runs as a background daemon and responds to D-Bus method calls. It does not usually require direct interaction from users or administrators.</p>
 <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>libkysysinfo</b></dt> 
<dd>System information library providing the underlying resolution data</dd> 
<dt><b>Qt D-Bus</b></dt> 
<dd>For D-Bus communication implementation  </dd>
</dl> <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
