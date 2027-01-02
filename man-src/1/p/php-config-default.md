---
title: "php-config.default(1)"
name: "php-config-default"
section: "1"
letter: "p"
url: "/docs/linux/man/1-php-config-default/"
description: "php-config – get information about PHP configuration and compile options"
---

<p>php-config – get information about PHP configuration and compile options</p> <h2>SYNOPSIS</h2>
<pre><code>php-config [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>php-config</b> is a simple shell script for obtaining information about installed PHP configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>Directory prefix where PHP is installed, e.g. /usr/local</dd> 
<dt><b>--includes</b></dt> 
<dd>List of -I options with all include files</dd> 
<dt><b>--ldflags</b></dt> 
<dd>LD Flags which PHP was compiled with</dd> 
<dt><b>--libs</b></dt> 
<dd>Extra libraries which PHP was compiled with</dd> 
<dt><b>--man-dir</b></dt> 
<dd>The directory prefix where the manpages is installed</dd> 
<dt><b>--extension-dir</b></dt> 
<dd>Directory where extensions are searched by default</dd> 
<dt><b>--include-dir</b></dt> 
<dd>Directory prefix where header files are installed by default</dd> 
<dt><b>--lib-dir</b></dt> 
<dd>Directory where libraries are installed by default</dd> 
<dt><b>--lib-embed</b></dt> 
<dd>PHP embed library name</dd> 
<dt><b>--php-binary</b></dt> 
<dd>Full path to php CLI or CGI binary</dd> 
<dt><b>--php-sapis</b></dt> 
<dd>Show all SAPI modules installed on the Debian system</dd> 
<dt><b>--configure-options</b></dt> 
<dd>Configure options to recreate configuration of current PHP installation</dd> 
<dt><b>--ini-path</b></dt> 
<dd>Directory from which PHP reads its INI configuration file (php.ini)</dd> 
<dt><b>--ini-dir</b></dt> 
<dd>Directory from which PHP scans for additional INI configuration files</dd> 
<dt><b>--version</b></dt> 
<dd>PHP version</dd> 
<dt><b>--vernum</b></dt> 
<dd>PHP version as integer</dd>
</dl>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-php/">php</a></b>(1)</p> <h2>VERSION INFORMATION</h2>
<p>This manpage describes <b>php</b>, version 8.5.9.</p> <h2>COPYRIGHT</h2>
<p>Copyright © The PHP Group</p>
<p>This source file is subject to version 3.01 of the PHP license, that is bundled with this package in the file LICENSE, and is available through the world-wide-web at the following url:</p>
<p><b>https://www.php.net/license/3_01.txt</b></p>
<p>If you did not receive a copy of the PHP license and are unable to obtain it through the world-wide-web, please send a note to <b>license@php.net</b> so we can mail you a copy immediately.</p>
