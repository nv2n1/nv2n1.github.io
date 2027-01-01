---
title: "XMLTV::Supplement(3)"
name: "xmltv-supplement"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-supplement/"
description: "XMLTV::Supplement – Supplementary file loader for XMLTV grabbers"
---

<p>XMLTV::Supplement – Supplementary file loader for XMLTV grabbers</p> <h2>DESCRIPTION</h2>
<p>Utility library that loads supplementary files for xmltv-grabbers and other programs in the xmltv-distribution.</p>
<p>Supplementary files can be loaded either via http or from a local file, depending on the configuration of the module. The default is to load the files from http://supplement.xmltv.org. This can be changed by setting the environment variable XMLTV_SUPPLEMENT to the new root-directory or root-url for supplementary files.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>All these functions are exported on demand.</p>
<dl> 
<dt>GetSupplement</dt> 
<dd>Load a supplement file and return it as a string. Takes two parameters: directory and filename.  <pre>    my $content = GetSupplement( 'tv_grab_uk_rt', 'channel_ids' );
    </pre> <p>GetSupplement will always return a string with the content. If it fails to get the content, it prints an error-message and aborts the program.</p> </dd> 
<dt>GetSupplementLines</dt> 
<dd>Load a supplement file and return it as an array. Any comments or blank lines will be removed. Takes two parameters: directory and filename.  <pre>    my $content = GetSupplementLines( 'tv_grab_uk_rt', 'channel_ids' );
    </pre> <p>GetSupplementLines will always return an array with the content. If it fails to get the content, it prints an error-message and aborts the program.</p> </dd> 
<dt>GetSupplementFile</dt> 
<dd>Get the supplement file from the local machine</dd> 
<dt>GetSupplementUrl</dt> 
<dd>Get the supplement file from a URL</dd> 
<dt>GetSupplementDir</dt> 
<dd>Get the base directory containing supplementary files. <br/> e.g. $ENV{HOME}/.xmltv/supplement</dd> 
<dt>SetSupplementRoot</dt> 
<dd>Set the root directory for loading supplementary files.  <pre>    SetSupplementRoot( '/usr/share/xmltv' );
    SetSupplementRoot( 'http://my.server.org/xmltv' );
    </pre> </dd> 
<dt>GetSupplementRoot</dt> 
<dd>Get the root directory for loading supplementary files.</dd>
</dl> <h2>CACHING</h2>
<p>The module stores all downloaded files in a cache. The cache is stored on disk in ~/.xmltv/supplement on Unix and in CSIDL_LOCAL_APPDATA//xmltv/supplement on Windows.</p>
<p>If a file has been downloaded less than 1 hour ago, the file from the cache is used without contacting the server. Otherwise, if the file has been downloaded more than 1 hour ago, then the module checks with the server to see if an updated file is available and downloads it if necessary.</p>
<p>If the server does not respond or returns an error-message, a warning is printed to STDERR and the file from the cache is used.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The XMLTV_SUPPLEMENT environment variable can be used to tell the module where the supplementary files are found.</p>

<pre>  XMLTV_SUPPLEMENT=/usr/share/xmltv
  XMLTV_SUPPLEMENT=http://supplementary.xmltv.se
</pre>
<p>The XMLTV_SUPPLEMENT_VERBOSE environment variable can be used to get more debug output from XMLTV::Supplement.</p>

<pre>  XMLTV_SUPPLEMENT_VERBOSE=1
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 Mattias Holmlund.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
