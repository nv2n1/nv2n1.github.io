---
title: "NetSDS::Const(3)"
name: "netsds-const"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-const/"
description: "NetSDS::Const – common NetSDS constants"
---

<p>NetSDS::Const – common NetSDS constants</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Const;
        print "XML encoding is " . XML_ENCODING;
        print "Week contains " . INTERVAL_WEEK . " seconds";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides most common constants like default encoding and language, time intervals, etc.</p> <h2>LANGUAGE AND ENCODINGS</h2>
<dl> 
<dt><b>LANG_BE</b> - &quot;be&quot;</dt> 
 
<dt><b>LANG_DE</b> - &quot;de&quot;</dt> 
 
<dt><b>LANG_EN</b> - &quot;en&quot;</dt> 
 
<dt><b>LANG_RU</b> - &quot;ru&quot;</dt> 
 
<dt><b>LANG_UK</b> - &quot;uk&quot;</dt> 
 
<dt><b>DEFAULT_LANG</b> - &quot;ru&quot; in current version</dt> 
 
<dt><b>DEFAULT_ENCODING</b> - &quot;UTF8&quot;</dt> 

</dl> <h2>XML CONSTANTS</h2>
<dl> 
<dt><b>XML_VERSION</b> - 1.0</dt> 
 
<dt><b>XML_ENCODING</b> - &quot;UTF-8&quot;</dt> 

</dl> <h2>TIME INTERVALS</h2>
<dl> 
<dt><b>INTERVAL_MINUTE</b> - 60 seconds</dt> 
 
<dt><b>INTERVAL_HOUR</b> - 3600 seconds</dt> 
 
<dt><b>INTERVAL_DAY</b> - 86400 seconds</dt> 
 
<dt><b>INTERVAL_WEEK</b> - 604800 seconds</dt> 

</dl> <h2>AUTHOR</h2>
<p>Valentyn Solomko &lt;val@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
