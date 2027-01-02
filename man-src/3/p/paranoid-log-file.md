---
title: "Paranoid::Log::File(3)"
name: "paranoid-log-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-log-file/"
description: "Paranoid::Log::File – File Logging Functions"
---

<p>Paranoid::Log::File – File Logging Functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Log/File.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Log;
  
  startLogger('events', 'File', PL_DEBUG, PL_GE, 
    { 
      file   =&gt; '/var/log/events.log',
      mode   =&gt; O_TRUNC | O_CREAT | O_RDWR,
      perm   =&gt; 0600,
      syslog =&gt; 1,
    });</code></pre><h2>DESCRIPTION</h2>
<p>This provides a mechanism to log to log files. It will log arbitrarily long text, but also provides a syslog mode which limits log lines to 2048 and precedes text with the standard syslog preamble (date/time, host, process name/PID).</p>
<p>The only mandatory option is the <i>file</i> key/value pair. This module leverages Paranoid::IO's <i>popen</i>.</p>
<p><i>mode</i> defaults to O_CREAT | O_APPEND | O_WRONLY.'</p>
<p><i>perm</i> defaults to 0666 ^ UMASK</p>
<p><i>syslog</i> defaults to false. Enabling it causes every line to be formatted akin to syslog, along with the 2048 byte limit on messages.</p> <h2>OPTIONS</h2>
<p>The options recognized for use in the options hash are as follows:</p>

<pre>    Option      Value       Description
    -----------------------------------------------------
    file        string      file name of log file
    mode        integer     file mode to open with
    perm        integer     file permissions of newly 
                            created log files
    syslog      boolean     enable syslog-style format
</pre> <h2>SUBROUTINES/METHODS</h2>
<p><b>NOTE</b>: Given that this module is not intended to be used directly nothing is exported.</p> <h3>init</h3> <h3>logMsg</h3> <h3>addLogger</h3> <h3>delLogger</h3> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Filesystem</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid::Log</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>This isn't a high performance module when dealing with a high logging rate with high concurrency. This is due to the advisory locking requirement and the seeks to the end of the file with every message. This facility is intended as a kind of lowest-common denominator for programs that need some kind of logging capability.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
