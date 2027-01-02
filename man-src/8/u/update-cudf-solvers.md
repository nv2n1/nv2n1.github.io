---
title: "update-cudf-solvers(8)"
name: "update-cudf-solvers"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-cudf-solvers/"
description: "update-cudf-solvers – register available CUDF solvers as APT external solvers"
---

<p>update-cudf-solvers – register available CUDF solvers as APT external solvers</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>update-cudf-solvers</b> [<i>OPTION</i>]...</dt> 
 
<dt><b>update-cudf-solvers</b> [<i>OPTION</i>]... --remove</dt> 
 
<dt><b>update-cudf-solvers</b> [<i>OPTION</i>]... --list</dt> 

</dl><h2>DESCRIPTION</h2>
<p>update-cudf-solvers maintain the list of installed CUDF solvers and register them as external solvers for APT.</p>
<p>The first form (without mandatory options) should be invoked each time a new CUDF solver specification file is added to or removed from the CUDF solver specification directory (by default <i>/usr/share/cudf/solvers</i>). update-cudf-solvers will synchronize the differences with APT external solvers, by installing suitable symlinks to the <i>/usr/bin/apt-cudf</i> wrapper under <i>/usr/lib/apt/solvers</i>.</p>
<p>The second form (with the mandatory &quot;--remove&quot; option) will remove all installed external APT solvers that originated from CUDF solvers. It's a cleanup operation meant to be used only upon removal of the apt-cudf package.</p>
<p>The third form just lists available solvers and exit.</p>
<p>Note that other, non-CUDF based, APT external solvers might be present under <i>/usr/lib/apt/solvers</i>. update-cudf-solvers leaves the untouched and act only on (present or past) APT solvers corresponding to CUDF solvers.</p> <h2>TRIGGER-BASED OPERATION</h2>
<p>The directory <i>/usr/share/cudf/solvers</i> is monitored by a dpkg trigger that invokes update-cudf-solvers as needed. In all but exceptional circumstances, you should not be required to operate update-cudf-solvers manually.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
 
<dt>--debug</dt> 
<dd>Print debugging information during operation.</dd> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Show usage information and exit.</dd> 
<dt>-l</dt> 
 
<dt>--list</dt> 
<dd>List available solvers and exit. Both CUDF and APT's external solvers (AKA &quot;EDSP solvers&quot;) will be listed.</dd> 
<dt>-r</dt> 
 
<dt>--remove</dt> 
<dd>Unregister all CUDF solvers.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>apt-cudf</b>(8), README.cudf-solvers &lt;file:///usr/share/doc/apt-cudf/README.cudf-solvers&gt;, README.Debian &lt;file:///usr/share/doc/apt-cudf/README.Debian&gt;</p> <h2>AUTHOR</h2>
<p>Copyright: (C) 2011 Stefano Zacchiroli &lt;zack@debian.org&gt;</p>
<p>License: GNU Lesser General Public License (GPL), version 3 or above</p>
