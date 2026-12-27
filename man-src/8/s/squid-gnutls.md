---
title: "squid-gnutls(8)"
name: "squid-gnutls"
section: "8"
letter: "s"
url: "/docs/linux/man/8-squid-gnutls/"
description: "squid – HTTP web proxy caching server"
---

<p>squid – HTTP web proxy caching server</p> <h2>SYNOPSIS</h2>
<pre><code>squid [-dhisrvzCFNRSVYX] [--foreground] [-l facility ] [-f config-file ] [-[au] port ] [-k signal ] [-n service-name ] [-O command-line ]</code></pre><h2>DESCRIPTION</h2>
<p><b>squid</b> is a high-performance proxy caching server for web clients, supporting FTP, ICAP, ICP, HTCP and HTTP data objects. Unlike traditional caching software, Squid handles all requests in a single, non-blocking process.</p>
<p>Squid keeps meta data and especially hot objects cached in RAM, caches DNS lookups, supports non-blocking DNS lookups, and implements negative caching of failed requests.</p>
<p>Squid supports SSL, extensive access controls, and full request logging. By using the lightweight Internet Cache Protocols ICP, HTCP or CARP, Squid caches can be arranged in a hierarchy or mesh for additional bandwidth savings.</p>
<p>Squid consists of a main server program <b>squid</b> , some optional programs for custom processing and authentication, and some management and client tools. When squid starts up, it spawns a configurable number of helper processes, each of which can perform parallel lookups. This reduces the amount of time the cache waits for results.</p>
<p>Squid is derived from the ARPA-funded Harvest Project.</p>
<p>This manual page only lists the command line arguments. For details on how to configure Squid see the file <b>/etc/squid/squid.conf.documented,</b> the Squid wiki FAQ and examples at https://wiki.squid-cache.org/ , or the configuration manual on the Squid home page http://www.squid-cache.org/Doc/config/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a port</b></dt> 
<dd>Specify HTTP port number where Squid should listen for requests, in addition to any <b>http_port</b> specifications in <b>squid.conf</b></dd> 
<dt><b>-C</b></dt> 
<dd>Do not catch fatal signals.</dd> 
<dt><b>-d level</b></dt> 
<dd>Write debugging to stderr also.</dd> 
<dt><b>-f file</b></dt> 
<dd>Use the given config-file instead of <b>/etc/squid/squid.conf .</b> If the file name starts with a <b>!</b> or <b>|</b> then it is assumed to be an external command or command line. Can for example be used to pre-process the configuration before it is being read by Squid. To facilitate this Squid also understands the common #line notion to indicate the real source file.</dd> 
<dt><b>-F</b></dt> 
<dd>Don't serve any requests until store is rebuilt.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message.</dd> 
<dt><b>-i</b></dt> 
<dd>Install as a Windows Service (see <b>-n</b> option).</dd> 
<dt><b>-k reconfigure | rotate | shutdown | interrupt | kill | debug | check | parse</b></dt> 
<dd>Parse configuration file, then send signal to running copy (except <b>-k parse</b> ) and exit.</dd> 
<dt><b>-l facility</b></dt> 
<dd>Use specified syslog facility. Implies <b>-s</b></dd> 
<dt><b>-n name</b></dt> 
<dd>Specify Windows Service name to use for service operations, default is: <b>Squid</b></dd> 
<dt><b>-N</b></dt> 
<dd>No daemon mode.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Parent process does not exit until its children have finished. It has no effect with <b>-N</b> which does not fork/exit at startup.</dd> 
<dt><b>--kid roleID</b></dt> 
<dd>Play a given SMP kid process role, with a given ID. Do not use this option. It is meant for the master process use only.</dd> 
<dt><b>-O options</b></dt> 
<dd>Set Windows Service Command line options in Registry.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove a Windows Service (see <b>-n</b> option).</dd> 
<dt><b>-R</b></dt> 
<dd>Do not set <b>REUSEADDR</b> on port.</dd> 
<dt><b>-s</b></dt> 
<dd>Enable logging to syslog. Also configurable in <b>/etc/squid/squid.conf</b></dd> 
<dt><b>-S</b></dt> 
<dd>Double-check swap during rebuild.</dd> 
<dt><b>-u port</b></dt> 
<dd>Specify ICP port number (default: 3130), disable with 0.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and build details.</dd> 
<dt><b>-X</b></dt> 
<dd>Force full debugging.</dd> 
<dt><b>-Y</b></dt> 
<dd>Only return <b>UDP_HIT</b> or <b>UDP_MISS_NOFETCH</b> during fast reload.</dd> 
<dt><b>-z</b></dt> 
<dd>Create missing swap directories and other missing cache_dir structures, then exit. All cache_dir types create the configured top-level directory if it is missing. Other actions are type-specific. For example, ufs-based storage systems create missing L1 and L2 directories while Rock creates the missing database file.</dd>
<dd>This option does not enable validation of any present swap structures. Its focus is on creation of missing pieces. If nothing is missing, squid -z just exits. If you suspect cache_dir corruption, you must delete the top-level cache_dir directory before running squid -z.</dd> 
 
<dd>By default, squid -z runs in daemon mode (so that configuration macros and other SMP features work as expected), returning control to the caller before cache_dirs are fully initialized. If run from init scripts or daemon managers, the caller often needs to wait for the initialization to complete before proceeding further. Use <b>--foreground</b> option to prevent premature exits. To disable daemon mode, use <b>-N</b> option.</dd></dl> <h2>FILES</h2>
<p>Squid configuration files located in /etc/squid/:</p>
<dl> 
<dt>squid.conf</dt> 
<dd>The main configuration file. You must initially make changes to this file for <b>squid</b> to work. For example, the default configuration only allows access from RFC private LAN networks. Some packaging distributions block even that.</dd> 
<dt>squid.conf.default</dt> 
<dd>Reference copy of the configuration file. Always kept up to date with the version of Squid you are using.</dd> 
 
<dd>Use this to look up the default configuration settings and syntax after upgrading.</dd> 
<dt>squid.conf.documented</dt> 
<dd>Reference copy of the configuration file. Always kept up to date with the version of Squid you are using.</dd> 
 
<dd>Use this to read the documentation for configuration options available in your build of Squid. The online configuration manual is also available for a full reference of options. <b>see</b>http://www.squid-cache.org/Doc/config/</dd> 
<dt>msntauth.conf</dt> 
<dd>The main configuration file for the Sample MSNT authenticator.</dd> 
<dt>errorpage.css</dt> 
<dd>CSS Stylesheet to control the display of generated error pages. Use this to set any company branding you need, it will apply to every language Squid provides error pages for.</dd>
</dl>
<p>Some files also located elsewhere:</p>
<dl> 
<dt>/usr/share/squid/mime.conf (mime_table)</dt> 
<dd>MIME type mappings for FTP gatewaying</dd> 
<dt>/usr/share/squid/errors</dt> 
<dd>Location of Squid error pages and templates.</dd>
</dl> <h2>AUTHOR</h2>
<p>Squid was written over many years by a changing team of developers and maintained in turn by <i>Duane Wessels &lt;duane@squid-cache.org&gt;</i> <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i> <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p>
<p>With contributions from many others in the Squid community. see CONTRIBUTORS for a full list of individuals who contributed code. see CREDITS for a list of major code contributing copyright holders.</p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>basic_pam_auth (8), </b> <b>basic_ldap_auth (8), </b> <b>ext_ldap_group_acl (8), </b> <b>ext_session_acl (8), </b> <b>ext_unix_group_acl (8), </b> <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
