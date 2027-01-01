---

title: "licensecheck(1)"
name: "licensecheck"
section: "1"
letter: "l"
url: "/docs/linux/man/1-licensecheck/"
description: "licensecheck – simple license checker for source files"
---

<p>licensecheck – simple license checker for source files</p> <h2>VERSION</h2>
<p>Version v3.3.9</p> <h2>SYNOPSIS</h2>
<pre><code>    licensecheck [ --help | --version ]
    licensecheck [ --list-licenses | --list-naming-schemes ]
    licensecheck [OPTION...] PATH [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>licensecheck</b> attempts to determine the license that applies to each file passed to it, by searching the start of the file for text belonging to various licenses.</p>
<p>If any of the arguments passed are directories, <b>licensecheck</b> will add the files contained within to the list of files to process.</p>
<p>When multiple <i>PATH</i>s are provided, only files matching <b>--check</b> and not <b>--ignore</b> are checked.</p> <h2>OPTIONS</h2> <h3>Resolving patterns</h3>
<dl> 
<dt><b>--shortname-scheme</b></dt> 
<dd><i>Since v3.2.</i> <p>comma-separated priority list of license naming schemes to use for license identifiers (default value: unset (use verbose description))</p> </dd> 
<dt><b>--list-licenses</b></dt> 
<dd><i>Since v3.2.</i> <p>list identifiers for all detectable licenses and exit</p> </dd> 
<dt><b>--list-naming-schemes</b></dt> 
<dd><i>Since v3.2.</i> <p>list all available license naming schemes and exit</p> </dd>
</dl> <h3>Selecting files</h3>
<dl> 
<dt><b>-c</b> <i>REGEX</i>, <b>--check</b>=<i>REGEX</i></dt> 
<dd><i>Since v2.10.10.</i> <p>regular expression of files to include when more than one <i>PATH</i> is provided (default value: common source files)</p> </dd> 
<dt><b>-i</b> <i>REGEX</i>, <b>--ignore</b>=<i>REGEX</i></dt> 
<dd><i>Since v2.10.10.</i> <p>regular expression of files to skip when more than one <i>PATH</i> is provided (default value: some backup and VCS files)</p> </dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd><i>Since v2.10.7.</i> <p>traverse directories recursively</p> </dd>
</dl> <h3>Parsing contents</h3>
<dl> 
<dt><b>-l</b> <i>N</i>, <b>--lines</b>=<i>N</i></dt> 
<dd><i>Since v2.10.3.</i> <p>number of lines to parse from top of each file; implies optimistic search including only first cluster of detected copyrights or licenses; set to <i>0</i> to parse the whole file (and ignore <b>--tail</b>) (default value: <i>60</i>)</p> </dd> 
<dt><b>--tail</b>=<i>N</i></dt> 
<dd><i>Since v2.15.10.</i> <p>number of bytes to parse from bottom of each file when parsing only from top of each file and finding nothing there; set to 0 to avoid parsing from end of file (or set <b>--lines</b> to <i>0</i> and ignore this setting) (default value: 5000 (roughly 60 lines))</p> </dd> 
<dt><b>-e</b> <i>CODEC</i>, <b>--encoding</b>=<i>CODEC</i></dt> 
<dd><i>Since v2.15.10.</i> <p>try decode source files from the specified codec, with &quot;iso-8859-1&quot; as fallback (default value: unset (no decoding))</p> </dd>
</dl> <h3>Reporting results</h3>
<dl> 
<dt><b>--copyright</b></dt> 
<dd><i>Since v2.10.7.</i> <p>add copyright statements to license information</p> </dd> 
<dt><b>-s</b>, <b>--skipped</b></dt> 
<dd><i>Since v3.3.0.</i> <p>Log files in <i>PATH</i>s matching neither <b>--check</b> nor <b>--ignore</b> as warnings (default: log as debug)</p> </dd> 
<dt><b>-m</b>, <b>--machine</b></dt> 
<dd><i>Since v2.12.2.</i> <p>print license information as &quot;TAB&quot;-separated fields, for processing with line-oriented tools like &quot;awk&quot; and &quot;sort&quot;</p> </dd> 
<dt><b>--[no-]deb-machine</b></dt> 
<dd><i>Since v3.0.0.</i> <p>print license information like a Debian copyright file; implies <b>--copyright</b> and <b>--shortname-scheme</b>=<i>debian,spdx</i></p> </dd> 
<dt><b>--list-delimiter</b>=<i>PRINTF</i></dt> 
<dd><i>Since v3.0.18.</i> <p>printf-string used between multiple plain list items in Debian copyright file (default value: <i>'\n '</i> (NEWLINE SPACE))</p> </dd> 
<dt><b>--rfc822-delimiter</b>=<i>PRINTF</i></dt> 
<dd><i>Since v3.0.18.</i> <p>printf-string used between multiple RFC822-style items in Debian copyright file (default value: <i>'\n  '</i> (NEWLINE SPACE SPACE))</p> </dd> 
<dt><b>--copyright-delimiter</b>=<i>PRINTF</i></dt> 
<dd><i>Since v3.0.19.</i> <p>printf-string used between years and owners in Debian copyright file (default value: <i>', '</i> (COMMA SPACE))</p> </dd> 
<dt><b>--[no-]merge-licenses</b></dt> 
<dd><i>Since v3.0.0.</i> <p>merge same-licensed files in Debian copyright file</p> </dd>
</dl> <h3>General</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version and copyright information and exit</dd> 
<dt><b>--quiet</b>, <b>--verbose</b>, <b>--debug</b>, <b>--trace</b></dt> 
<dd><i>Since v3.3.0.</i> <p>Emit only error messages to STDERR (with option <b>--quiet</b>), or (in addition errors and warnings) also notices/debug/traces. The more &quot;noisy&quot; option wins if several are set. (default: emit errors and warnings</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>NO_COLOR</dt> 
<dd>If defined, will disable color. Consulted before COLOR.</dd> 
<dt>COLOR</dt> 
<dd>Can be set to 0 to explicitly disable colors. The default is to use color when connected to a terminal.</dd> 
<dt>LOG_LEVEL =item QUIET =item VERBOSE =item DEBUG =item TRACE</dt> 
<dd>Used to emit varying details about discoveries to STDERR when verbosity is not set using either of options <b>--quiet</b>, <b>--verbose</b>, <b>--debug</b> or <b>--trace</b>. See Log::Any::Adapter::Screen for more details.</dd> 
<dt>LOG_PREFIX</dt> 
<dd>The default formatter groks these variables. See <b>formatter</b> in Log::Any::Adapter::Screen for more details.</dd>
</dl> <h2>CAVEATS</h2>
<p>The exact output may change between releases, due to the inherently fragile scanning of unstructured data, and the ongoing improvements to detection patterns. For some level of stability, use one of the machine-readable output formats and define a <b>--shortname-scheme</b>.</p>
<p>Option <b>--deb-fmt</b> was deprecated since v3.2. Please use option <b>--shortname-scheme</b>=<i>debian,spdx</i> instead.</p> <h2>SEE ALSO</h2>
<p>Other similar tools exist.</p>
<p>Here is a list of known tools also command-line based and general-purpose:</p>
<dl> 
<dt>copyright-update &lt;https://github.com/jaalto/project--copyright-update&gt;</dt> 
<dd>Written in Perl.</dd> 
<dt>debmake &lt;http://anonscm.debian.org/git/collab-maint/debmake.git&gt;</dt> 
<dd>Written in Python. <p>Specific to Debian packages.</p> </dd> 
<dt>decopy &lt;https://anonscm.debian.org/git/collab-maint/decopy.git&gt;</dt> 
<dd>Written in Python.</dd> 
<dt>Licensee &lt;http://ben.balter.com/licensee/&gt;</dt> 
<dd>Written in Ruby.</dd> 
<dt>LicenseFinder &lt;https://github.com/pivotal/LicenseFinder&gt;</dt> 
<dd>Written in Ruby.</dd> 
<dt>ninka &lt;http://ninka.turingmachine.org/&gt;</dt> 
<dd>Written in C++. <p>Used in FOSSology &lt;http://fossology.org/&gt; (along with Monk and Nomos apparently unavailable as standalone command-line tools).</p> </dd> 
<dt>ripper &lt;https://github.com/odeke-em/ripper&gt;</dt> 
<dd>Written in Go.</dd> 
<dt>scancode-toolkit &lt;https://github.com/nexB/scancode-toolkit&gt;</dt> 
<dd>Written in Python.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This program is based on the script &quot;licensecheck&quot; from the KDE SDK, originally introduced by Stefan Westerfeld &quot;&lt;stefan@space.twc.de&gt;&quot;.</p>

<pre>  Copyright © 2007, 2008 Adam D. Barratt
  Copyright © 2012 Francesco Poli
  Copyright © 2016-2022 Jonas Smedegaard
  Copyright © 2017-2022 Purism SPC
</pre>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, either version 3, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.</p>
<p>You should have received a copy of the GNU Affero General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
