---
title: "Dpkg::Copyright::Scanner(3)"
name: "dpkg-copyright-scanner"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-copyright-scanner/"
description: "Dpkg::Copyright::Scanner – This modules scans current package directory to extract copyright and license information."
---

<pre> Dpkg::Copyright::Scanner - Scan files to provide copyright data
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Dpkg::Copyright::Scanner qw/print_copyright scan_files/;
 # print copyright data on STDOUT
 print_copyright;
 # return a data structure containing copyright information
 my @copyright_data = scan_files();</code></pre><h2>DESCRIPTION</h2>
<p>This modules scans current package directory to extract copyright and license information. Information are packed in a way to ease review and maintenance. Files information is grouped with wildcards ('*') to reduce the list of files.</p> <h3>About LICENSE and README files</h3>
<p>Projects often store global copyright information, i.e. information that apply to all files of a project (unless specified otherwise in some files) in README or LICENSE or COPYING file.</p>
<p>The information contained in these files id merged and applied to the directory entry that contain them.</p>
<p>I.e files like:</p>

<pre> foo_comp/README: (c) 2018 Joe, GPL-2
 foo_comp/LICENSE: (c) 2017 Max, GPL-3
</pre>
<p>yield the following copyright entries:</p>

<pre> foo_comp/*:
 Copyright: 2018 Joe
   2019 Max
 License: GPL-2 or GPL-3
 README:
 Copyright: 2018 Joe
 License: GPL-2
</pre> <h2>Ignoring files to scan</h2>
<p>By default, scanner scans all source files and skip binary files, backup and archive files.</p>
<p>If needed, this behavior can tuned with &quot;debian/copyright-scan-patterns.yml&quot; file. This YAML file contains a list of suffixes or patterns to ignore that are added to the default list. Any file that is ignored will be shown as &quot;skipped&quot;.</p>
<p>This file must have the following structure (all fields are optional and order does not matter):</p>

<pre> ---
 ignore :
   suffixes :
     - yml
   pattern :
     - /t/
     - /models/
     - /debian/
     - /Changes
</pre>
<p>Do not specify the dot with the suffixes. This will be added by the scanner.</p> <h2>Filling the blanks</h2>
<p>Sometimes, upstream coders are not perfect: some source files cannot be parsed correctly or some legal information is missing.</p>
<p>All scanned files, even without copyright or license will be used. A warning will be shown for each file with missing information.</p>
<p>Instead of patching upstream source files to fill the blank, you can specify the missing information in a special file. This file is &quot;debian/fill.copyright.blanks.yml&quot;. It should contain a &quot;mapping&quot; YAML structure (i.e. a hash), where the key is a Perl pattern used to match a path.</p>
<p>If the source of the package contains a lot of files without legal information, you may need to specify there information for a whole directory (See the &quot;/src&quot; dir in the example below).</p>
<p>For instance:</p>

<pre> ---
 debian:
   copyright: 2015, Marcel
   license: Expat
 src/:
   copyright: 2016. Joe
   license: Expat
 share/pkgs/openSUSE/systemd/onedsetup:
   copyright: 2015, Marcel
 share/vendor/ruby/gems/rbvmomi/lib/rbvmomi.*\.rb:
   license: Expat
 .*/NOTICE:
   skip: 1
 share/websockify/:
   license: LGPL-2
 src/sunstone/:
   license: Apache-2.0
   forwarded-comment: found main license in foo.cc
 src/garbled/:
   'override-copyright': 2016 Marcel Mézigue
   comment: for bookkeeping
</pre>
<p>Patterns are matched from the beginning a path. I.e. &quot;share/websockify/&quot; pattern will match &quot;share/websockify/foo.rb&quot; but will not match &quot;web/share/websockify/foo.rb&quot;.</p>
<p>Patterns are tried in reversed sorted order. I.e. the data attached to more specific path (e.g. &quot;3rdparty/foo/blah.c&quot;) are applied before more generic patterns (e.g. &quot;3rdparty/foo/&quot;</p>
<p>The &quot;license&quot; key must contain a license short name as returned by &quot;license_check&quot;.</p>
<p>When &quot;skip&quot; is true, the file is skipped like a file without any information.</p>
<p>The &quot;forwared-comment&quot; value is copied verbation to the &quot;Comment&quot; field of the target entry in Debian copyright file (unless &quot;skip&quot; is true).</p>
<p>The &quot;comment&quot; value is ignored and can be used for book keeping.</p>
<p>The &quot;override-copyright&quot; and &quot;override-license&quot; keys can be used to ignore the copyright information coming from the source and provide the correct information. Use this as last resort for instance when the encoding of the owner is not ascii or utf-8 or when the license data is corrupted. Note that a warning will be shown each time an override key is used.</p> <h2>METHODS</h2> <h3>print_copyright</h3>
<p>Print copyright information on STDOUT like scan-copyrights.</p> <h3>scan_files ( %args )</h3>
<p>Return a data structure with copyright and license information.</p>
<p>The structure is a list of list:</p>

<pre> [
   [
     [ path1 ,path2, ...],
     copyright,
     license_short_name
   ],
   ...
 ]
</pre>
<p>Example:</p>

<pre> [
  [
    [ '*' ],
    '1994-2001, by Frank Pilhofer.',
    'GPL-2+'
  ],
  [
    [ 'pan/*' ],
    '2002-2006, Charles Kerr &lt;charles@rebelbase.com&gt;',
    'GPL-2'
  ],
  [
    [
      'pan/data/parts.cc',
      'pan/data/parts.h'
    ],
    '2002-2007, Charles Kerr &lt;charles@rebelbase.com&gt;',
    'GPL-2'
  ],
 ]
</pre>
<p>Parameters in %args:</p>
<dl> 
<dt>quiet</dt> 
<dd>set to 1 to suppress progress messages. Should be used only in tests.</dd> 
<dt>long</dt> 
<dd>set to 1 to avoid squashing copyright ids. Useful to avoid output with wild cards.</dd>
</dl> <h2>Encoding</h2>
<p>The output of licensecheck is expected to be utf-8. Which means that the source files scanned by licensecheck should also be encoded in utf-8. This program will abort if invalid utf-8 characters are found.</p> <h2>BUGS</h2>
<p>Extracting license and copyright data from unstructured comments is not reliable. User must check manually the files when no copyright info is found or when the license is unknown.</p>
<p>Source files are assumed to be utf8 (or ascii). Using files with invalid characters will break &quot;cme&quot;. In this case, you can:</p>
<ul> <li>Patch source files to use utf-8 encoding.</li> <li>Use the &quot;fill copyright blank&quot; mechanism described above with &quot;copyright-override&quot; to provide an owner name with the correct encoding.</li> <li>File a bug against licensecheck package to find a better solution.</li>
</ul> <h2>SEE ALSO</h2>
<p>licensecheck, &quot;licensecheck2dep5&quot; from &quot;cdbs&quot; package</p> <h2>AUTHOR</h2>
<p>Dominique Dumont &lt;dod@debian.org&gt;</p>
