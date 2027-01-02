---
title: "lcm-source(1)"
name: "lcm-source"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcm-source/"
description: "lcm_source – Transmit random messages over the LC Communications library"
---

<p>lcm_source – Transmit random messages over the LC Communications library</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcm_source </b><i>[options]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>lcm_source</b> is a utility for testing the Lightweight Communications library (LC). <b>lcm_source</b> transmits random messages on either a specified LC channel or random LC channels. Messages can be randomly sized, or a specified fixed size.</p>
 <h2>OPTIONS</h2>
<p>The following options are provided by <b>lcm_source</b>:</p>
<dl> 
<dt><b>-m <i>CHAN</i></b></dt> 
<dd>Transmits messages on channel <i>CHAN</i> (default: random channels)</dd> 
<dt><b>-p <i>DELAY</i></b></dt> 
<dd>Wait <i>DELAY</i> microseconds between transmissions (default: 10000)</dd> 
<dt><b>-s <i>SIZE</i></b></dt> 
<dd>Transmit packets of size <i>SIZE</i> bytes. If <i>SIZE</i> is 0 (default), then packets are randomly sized between 1 and 65,000 bytes</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode. Prints a summary of each packet</dd> 
<dt><b>-h</b></dt> 
<dd>Prints this help text and exits.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>lcm-source is part of the Lightweight Communications and Marshalling (LCM) project. Permission is granted to copy, distribute and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version. See the file COPYING in the LCM distribution for more details regarding distribution.</p>
<p>LCM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details. You should have received a copy of the GNU Lesser General Public License along with LCM; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Albert Huang.</p>
