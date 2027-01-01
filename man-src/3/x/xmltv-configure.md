---
title: "XMLTV::Configure(3)"
name: "xmltv-configure"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-configure/"
description: "XMLTV::Configure – Configuration file handling for XMLTV grabbers"
---

<p>XMLTV::Configure – Configuration file handling for XMLTV grabbers</p> <h2>DESCRIPTION</h2>
<p>Utility library that helps grabbers read from configuration files and implement a configuration method that can be run from the command-line.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>All these functions are exported on demand.</p>
<dl> 
<dt>LoadConfig</dt> 
<dd>Takes the name of the configuration file to load as a parameter. <p>Returns a hashref with configuration fieldnames as keys. Note that the values of the hash are references to an array of values.</p> <p>Example: <br/> { <br/> username =&gt; [ 'mattias' ], <br/> password =&gt; [ 'xxx' ], <br/> channel =&gt; [ 'svt1.svt.se', 'kanal5.se' ], <br/> no_channel =&gt; ['svt2.svt.se' ], <br/> }</p> <p>Note that unselected options from a selectmany are collected in an entry named after the key with a prefix of 'no_'. See the channel and no_channel entry in the example. They are the result of a selectmany with id=channel.</p> <p>The configuration file must be in the format described in the file &quot;ConfigurationFiles.txt&quot;. If the file does not exist or if the format is wrong, LoadConfig returns undef.</p> </dd> 
<dt>SaveConfig</dt> 
<dd>Write a configuration hash in the format returned by LoadConfig to a file that can be loaded with LoadConfig. Takes two parameters, a reference to a configuration hash and a filename. <p>Note that a grabber should normally never have to call SaveConfig. This is done by the Configure-method.</p> </dd> 
<dt>Configure</dt> 
<dd>Generates a configuration file for the grabber. <p>Takes three parameters: stagesub, listsub and the name of the configuration file.</p> <p>stagesub shall be a coderef that takes a stage-name or undef and a configuration hashref as a parameter and returns an xml-string that describes the configuration necessary for that stage. The xml-string shall follow the xmltv-configuration.dtd.</p> <p>listsub shall be a coderef that takes a configuration hash as returned by LoadConfig as the first parameter and an option hash as returned by ParseOptions as the second parameter and returns an xml-string containing a list of all the channels that the grabber can deliver data for using the supplied configuration. Note that the listsub shall not use any channel-configuration from the hashref.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 Mattias Holmlund.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
