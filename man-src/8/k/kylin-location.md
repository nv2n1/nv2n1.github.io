---
title: "kylin-location(8)"
name: "kylin-location"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kylin-location/"
description: "kylin-location – KYLIN SDK Location Information Service"
---

<p>kylin-location – KYLIN SDK Location Information Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kylin-location</code></pre><h2>DESCRIPTION</h2>
<p><b>kylin-location</b> is a location information service in the KYLIN SDK system. This service provides geographic location information by determining the system's public IP address and querying location databases to obtain geographic coordinates and location details.</p>
<p>The service is implemented as a Python daemon that runs in the background and exposes its functionality through a D-Bus interface with the service name `com.kysdk.location`. It uses the Baidu Map API to resolve IP addresses to geographic locations.</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>IP Address Detection</b></dt> 
<dd>Automatically detects the system's public IP address by querying external services</dd> 
<dt><b>Geographic Location Resolution</b></dt> 
<dd>Uses Baidu Map API to resolve IP addresses to geographic coordinates and location information</dd> 
<dt><b>D-Bus Integration</b></dt> 
<dd>Exposes location information through D-Bus for inter-process communication</dd> 
<dt><b>JSON Format Response</b></dt> 
<dd>Returns location information in structured JSON format for easy parsing  </dd>
</dl> <h2>D-BUS INTERFACE</h2>
<p>The service implements the D-Bus interface `com.kysdk.location` with the following methods:</p>

<dl> 
<dt><b>getAddress()</b></dt> 
<dd>Returns geographic location information as a JSON string. The method: - Detects the system's public IP address - Queries the Baidu Map IP location API - Returns location data including coordinates, address details, and accuracy information - Returns error messages if the API query fails <p>The returned JSON structure contains: - status: API response status (0 for success) - address: Formatted address string - content: Detailed location information including: <br/> - point: Geographic coordinates (x/y or lat/lng) <br/> - address_detail: Detailed address components <br/> - accuracy: Location accuracy information</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/kylin-location</b></dt> 
<dd>Python script implementing the location service</dd> 
<dt><b>/usr/bin/kylin-location</b></dt> 
<dd>Service executable (symbolic link or wrapper)</dd> 
<dt><b>/etc/systemd/system/dbus_location.service</b></dt> 
<dd>Systemd service configuration file</dd> 
<dt><b>/var/log/location.log</b></dt> 
<dd>Log file for service operations and debugging information  </dd>
</dl> <h2>SERVICE</h2>
<p>The service runs as a systemd service with the following characteristics: - Service name: dbus_location.service - D-Bus name: com.kysdk.location - Object path: /com/kysdk/location - Type: D-Bus activated service - Restart policy: Always restarts automatically</p>
 <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>Python 3</b></dt> 
<dd>Required for executing the service script</dd> 
<dt><b>python-dbus</b></dt> 
<dd>For D-Bus communication</dd> 
<dt><b>python-requests</b></dt> 
<dd>For HTTP API requests</dd> 
<dt><b>python-gi</b></dt> 
<dd>For GLib main loop integration</dd> 
<dt><b>Internet connectivity</b></dt> 
<dd>Required for IP address detection and location API queries  </dd>
</dl> <h2>API INTEGRATION</h2>
<p>The service uses the Baidu Map IP Location API: - Endpoint: http://api.map.baidu.com/location/ip - API Key: Preconfigured in the service (4DPAeozisfSCUgSLuC14Ux4iXjeEYNGa) - Coordinate system: BD09LL (Baidu coordinate system)</p>
 <h2>LIMITATIONS</h2>
<dl> 
<dt><b>Internet Requirement</b></dt> 
<dd>Requires active internet connection to function properly</dd> 
<dt><b>External Service Dependency</b></dt> 
<dd>Depends on external services for IP detection (sohu.com) and location resolution (Baidu Map API)</dd> 
<dt><b>Accuracy</b></dt> 
<dd>Location accuracy depends on the external API and may vary by region</dd> 
<dt><b>Privacy</b></dt> 
<dd>Public IP address is sent to external services for location resolution  </dd>
</dl> <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)</p>
