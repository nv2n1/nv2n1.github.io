---
title: "update-perl-sax-parsers(8)"
name: "update-perl-sax-parsers"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-perl-sax-parsers/"
description: "update-perl-sax-parsers – (de)register Perl SAX parser modules"
---

<p>update-perl-sax-parsers – (de)register Perl SAX parser modules</p> <h2>SYNOPSIS</h2>
<p>update-perl-sax-parsers [options] --add parser_module</p><p>update-perl-sax-parsers [options] --remove parser_module</p><p>update-perl-sax-parsers [options] --update</p><h2>DESCRIPTION</h2>
<p><b>update-perl-sax-parsers</b> inserts, updates and removes individual Perl SAX parser module info files in the directory <i>/var/lib/libxml-sax-perl/ParserDetails.d</i> and the overall Perl SAX parser modules info file <i>/etc/perl/XML/SAX/ParserDetails.ini</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--add</b></dt> 
<dd>Adds the per-module info file for the indicated Perl SAX parser module to the directory <i>/var/lib/libxml-sax-perl/ParserDetails.d</i>.</dd> 
<dt><b>--remove</b></dt> 
<dd>Removes the per-module info file for Perl SAX parser module from the directory <i>/var/lib/libxml-sax-perl/ParserDetails.d</i>.</dd> 
<dt><b>--update</b></dt> 
<dd>updates the overall Perl SAX parser modules info file <i>/etc/perl/XML/SAX/ParserDetails.ini</i>. The modules will be listed in an order of ascending priority. See the PARSER PRIORITIES section below. <p>The file will be managed with <b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1), unless the <b>--file</b> option is used. See also the <b>--ucf</b> option below.</p> </dd> 
<dt><b>--directory</b></dt> 
<dd>When used with <b>--add</b> or with <b>--remove</b> indicates the ParserDetails.d directory to use for storing the per-module Perl SAX parser module info file. When used one or more times with <b>--update</b> indicates the ParserDetails.d directories to be used as source for generating the ParserDetails.ini file. Default is <i>/var/lib/libxml-sax-perl/ParserDetails.d</i>.</dd> 
<dt><b>--file</b></dt> 
<dd>Indicates the ParserDetails.ini file up be updated. Default is <i>/etc/perl/XML/SAX/ParserDetails.ini</i>.</dd> 
<dt><b>--priority XX</b></dt> 
<dd>Specifies the priority of the SAX parser module to be added. The priority will be encoded to the filename of the ParserDetails.d entry. See the PARSER PRIORITIES section below. <p>This option was added in version 0.3 of <b>update-perl-sax-parsers .</b> Use the value &quot;0&quot; to disable the encoding and match the behaviour of earlier versions of the script.</p> <p>The default priority value is 50, unless <b>--directory</b> was specified, in which case the default is 0 (disabled.)</p> </dd> 
<dt><b>--ucf X</b></dt> 
<dd>Forcibly enable (X != 0) or disable (X = 0) of <b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1). By default, <b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1) will be used to manage the ParserDetails.ini file when <b>--file</b> is <i>not</i> specified.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Prevents any diagnostic output.</dd> 
<dt><b>--test</b></dt> 
<dd>Prevents the modification of any files and enables debugging mode.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays the version information and exits.</dd> 
<dt><b>--help</b></dt> 
<dd>Display the usage information and exits.</dd>
</dl> <h2>PARSER PRIORITIES</h2>
<p>Starting with version 0.3 of <b>update-perl-sax-parsers ,</b> the parsers are assigned a priority value that is encoded into the names of the files in the ParserDetails.d directory. Specifically, the file name will be &quot;XX-Some::Module&quot;, where XX denotes the priority and Some::Module is the name of the parser module.</p>
<p>When <b>--update</b> is called, the parsers are listed in an order of ascending priority into the <i>ParserDetails.ini</i> file. The last parser in the file, ie. the one with the highest priority, is the <b>default</b> XML::SAX parser.</p>
<p>Parsers with the same priority are sorted alphabetically by their name. This is contrary to the behaviour of earlier versions, where the sort order was undefined and depended on the underlying file system.</p> <h2>NOTE</h2>
<p>Installing the original package from CPAN into /usr/local breaks the Debian package, since the former is in Perl's @INC before the latter. So, please don't do this.</p>
<p>If there's a new version of XML::SAX simply file a wishlist against the Debian package and wait for the update.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>/usr/share/doc/libxml-sax-perl/README.Debian</dt> 

</dl> <h2>AUTHORS</h2>
<p>Ardo van Rangelrooij &lt;ardo@debian.org&gt;</p>
<p>Niko Tyni &lt;ntyni@iki.fi&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001–2003 Ardo van Rangelrooij</p>
<p>Copyright © 2007 Niko Tyni</p>
<p>This is free software; see the GNU General Public Licence version 2 or later for copying conditions. There is <i>no</i> warranty.</p>
