---
title: "poundctl(8)"
name: "poundctl"
section: "8"
letter: "p"
url: "/docs/linux/man/8-poundctl/"
description: "poundctl – control the pound daemon"
---

<p>poundctl – control the pound daemon</p> <h2>SYNOPSIS</h2>
<pre><code>poundctl [-kVvh] [-C FILE] [-f FILE] [-i N] [-j] [-K FILE] [-S NAME] [-s SOCKET] [-T TEMPLATE-FILE] [-t TEMPLATE-NAME] COMMAND [/L/S/B] [ARG]</code></pre><h2>DESCRIPTION</h2>
<p>Displays status and controls various objects in the running instance of <b><a href="/docs/linux/man/8-pound/">pound</a></b>(8) proxy server.</p>
<p>The program communicates with the running <b>pound</b> program via a UNIX <i>control socket</i>, or remotely, via HTTP. The URL of the control socket is looked up in the following locatiions, in that order:</p>
<dl> 
<dt><b>~/.poundctl</b></dt> 
<dd>Main <b>poundctl</b> configuration file.</dd> 
<dt><b>pound.cfg</b></dt> 
<dd>The program scans it for a <b>Control</b> statement and obtains control socket name from it.</dd> 
<dt>Argument of the</dt> 
<dd><b>-s</b> command line option.</dd>
</dl>
<p>The <i>COMMAND</i> argument instructs the program what action it is supposed to perform. Missing <i>COMMAND</i> is equivalent to <b>list</b>. All commands take the <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i> argument, which specifies the <b>pound</b> object to apply the command to. Here, <i>L</i>, <i>S</i>, and <i>B</i> stand for the identifiers of <i>listener</i>, <i>service</i> and <i>backend</i>, correspondingly. For listeners and services, both numeric identifiers or symbolic names are allowed. Numeric identifiers refer to the ordinal number of the listener in the configuration file, or service within the enclosing listener (or in the configuration file, if <i>L</i> is <b>-</b>, see below). Symbolic names refer to the names assigned with the corresponding <b>ListenHTTP</b>, <b>ListenHTTPS</b>, or <b>Service</b> statement in the configuration file. The identifier <i>B</i> is always numeric and refers to the ordinal number of the backend in the service.</p>
<p>Depending on the command, either <i>B</i> or both /<i>S</i>/<i>B</i>/ may be omitted. For example, the following command will disable backend 2 in service 1 of listener 0:</p>

<pre>poundctl disable /0/1/2
</pre>
<p>In contrast, the following command disables the listener 0 itself:</p>

<pre>poundctl disable /0
</pre>
<p>A dash in place of <i>L</i> stands for global scope. Thus, e.g.:</p>

<pre>poundctl disable /-/1
</pre>
<p>disables the service 1 defined in the global scope of <b>pound.cfg</b>.</p>
<p>The following commands are available:</p>
<dl> 
<dt><b>core</b></dt> 
<dd>Show core status: daemon PID, uptime, worker statistics, etc.</dd> 
<dt><b>list</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i></dt> 
<dd>List status of the given object and its subordinates. Without argument, shows all listeners and underlying objects.</dd> 
<dt><b>log</b> [<b>/</b>]</dt> 
<dd>Show global log level</dd> 
<dt><b>log</b> <b>/</b><i>L</i></dt> 
<dd>Show log level configured for listener <i>L</i>.</dd> 
<dt><b>log</b> <b>/</b>[<i>L</i>] <i>F</i></dt> 
<dd>Set log level <i>F</i> globally (if first argument is <b>/</b>) or for the listener <i>L</i>.</dd>
<dd><i>F</i> must be a symbolic name of a built-in format or a format defined with the <b>LogFormat</b> configuration keyword.</dd></dl>
<dl> 
<dt><b>log</b> -d [<b>/</b><i>L</i>]</dt> 
<dd>Delete (clear) log level settings. Without arguments, or with <b>/</b> as an argument, clears global log level. This is equivalent to setting it to <b>null</b>. If the argument is <b>/</b><i>L</i>, log level setting of the listener <i>L</i> is cleared, resulting in global log level being applied to it.</dd> 
<dt><b>enable</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i></dt> 
<dd>Enable listener, service, or backend.</dd> 
<dt><b>on</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i></dt> 
<dd>Same as <b>enable</b>.</dd> 
<dt><b>disable</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i></dt> 
<dd>Disable listener, service, or backend.</dd> 
<dt><b>off</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i></dt> 
<dd>Same as <b>disable</b>.</dd> 
<dt><b>delete</b> <b>/</b><i>L</i><b>/</b><i>S</i> <i>KEY</i></dt> 
<dd>Delete the session with the given key. Notice that backend may not be specified.</dd> 
<dt><b>add</b> <b>/</b><i>L</i><b>/</b><i>S</i><b>/</b><i>B</i> <i>KEY</i></dt> 
<dd>Add a session with the given key.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration is read from file <b>.poundctl</b> located in the user home directory. It is not an error if that file does not exist.</p>
<p>Alternative location of the configuration file can be specified via the <b>POUNDCTL_CONF</b> environment variable. Setting that variable to an empty value disables the configuration.</p>
<p>The file consists of simple statements and sections, delimited by any amount of newlines. Comments are introduced by <b>#</b> sign and extend to the end of physical line where it appears.</p>
<p>Simple statements consist of a keyword and value separated by any amount of whitespace. Leading and trailing whitespace is ignored.</p>
<p>Sections begin with a keyword and value separated by any amount of whitespace as well. They are followed by a newline and any number of statements belonging to that section. Sections end with a word <b>End</b> on a line by itself.</p>
<p>The following statements are defined:</p>
<dl> 
<dt><b>URL &quot;</b><i>URL</i><b>&quot;</b></dt> 
<dd>Sets the URL of the @command{pound} management socket. The value is either a file name of a UNIX socket file, or a remote URL (http or https).</dd> 
<dt><b>CAFile &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>Read certificate authority certificate from <i>FILE</i>.</dd> 
<dt><b>CAPath &quot;</b><i>DIR</i><b>&quot;</b></dt> 
<dd>Read certificate authority certificates from PEM files located in the directory <i>DIR</i>.</dd> 
<dt><b>ClientCert &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>Read client certificate and private key from <i>FILE</i>. Use this if <b>pound</b> configuration requires client authentication using the <b>ClientCert</b> statement.</dd> 
<dt><b>Verify</b><i> bool</i></dt> 
<dd>Enables or disables peer certificate verification. The default is <b>on</b>.</dd> 
<dt><b>TemplateFile &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>Name of the template file (see below).</dd> 
<dt><b>TemplateName &quot;</b><i>NAME</i><b>&quot;</b></dt> 
<dd>Name of the template to use.</dd> 
<dt><b>TemplatePath &quot;</b><i>FILE</i><b>&quot;</b></dt> 
<dd>Search path for template files.</dd>
</dl>
<p>Multiple <b>Server</b> sections can appear in the file. They provide a convenient way to organize management of multiple <b>pound</b> servers. You define the settings for each remote <b>pound</b> servers (URL, etc.) in a separate <b>Server</b> section identified by a unique name. Then, when you need to manage that particular server, you identify it by using the <b>-S </b><i>NAME</i> command line option.</p>
<p>Syntactically, each section is</p>

<pre>Server &quot;<i>NAME</i>&quot;
  <i>...</i>
End  
</pre>
<p>where ellipsis denotes one or more of the following statements: <b>URL</b>, <b>CAFile</b>, <b>CAPath</b>, <b>ClientCert</b>, <b>Verify</b>.</p> <h2>TEMPLATES</h2>
<p>Information received from <b>pound</b> is formatted as a JSON object. To produce human-readable output, <b>poundctl</b> uses a <i>template</i>, i.e. a text written in a domain-specific language expressly designed for that purpose. The template language complies, in general, with the specification in &lt;https://pkg.go.dev/text/template&gt;. Refer to <b>poundctl.tmpl</b>(5), for a detailed description.</p>
<p>Templates are looked up in template file <b>poundctl.tmpl</b>. This file is searched in template search path which is, by default, the file <b>.poundctl.tmpl</b> in the user home directory and the file <b>poundctl.tmpl</b> (without the leading dot) in the <i>program</i> <i>data directory</i>, normally <b>/usr/share/pound</b>. The default search path can be changed from configuration file, using the <b>TemplatePath</b> statement of by setting the environment variable <b>POUND_TMPL_PATH</b>, which see. To examine the default value of the search path, use the <b>-V</b> command line option.</p>
<p>The template file to use can be requested from the configuration file, via the <b>TemplateFile</b> statement, or from the command line using the <b>-t</b> option. In this case, template search path in not searched and the supplied file is used verbatim.</p>
<p>Unless instructed otherwise, <b>poundctl</b> uses the template &quot;default&quot;. You can request another template name using the <b>TemplateName</b> configuration statement, or from command line, using the <b>-T</b> option.</p>
<p>The default <b>poundctl.tmpl</b> file defines two templates: <b>default</b> and <b>xml</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C </b><i>FILE</i></dt> 
<dd>Load certificate authority files from <i>FILE</i>. <i>FILE</i> can also be a directory containing CA certificates in PEM format.</dd> 
<dt><b>-f </b><i>FILE</i></dt> 
<dd>Location of <b>pound</b> configuration file.</dd> 
<dt><b>-i </b><i>N</i></dt> 
<dd>Sets indentation level for JSON output.</dd> 
<dt><b>-j</b></dt> 
<dd>JSON output format.</dd> 
<dt><b>-K </b><i>FILE</i></dt> 
<dd>Load client certificate and key from <i>FILE</i> and send them to the server during handshake for authentication.</dd> 
<dt><b>-k</b></dt> 
<dd>Disable peer verification.</dd> 
<dt><b>-h</b></dt> 
<dd>Shows a short help output and exit.</dd> 
<dt><b>-S </b><i>NAME</i></dt> 
<dd>Operate on server defined in <b>.poundctl</b> file, section <b>Server &quot;</b><i>NAME</i><b>&quot;</b>.</dd> 
<dt><b>-s </b><i>SOCKET</i></dt> 
<dd>Sets control socket pathname. <i>SOCKET</i> can also be a URL in the form:</dd>
<dd>{<b>http</b>|<b>https</b>}<b>://</b>[<i>USER</i>[<b>:</b><i>PASS</i>]<b>@</b>]<i>HOSTNAME</i>[<b>:</b><i>PORT</i>][<b>/</b><i>PATH</i>]</dd> 
 
<dd>where <b>{|}</b> denote alternative forms and <b>[]</b> enclose optional parts.</dd></dl>
<dl> 
<dt><b>-T </b><i>TEMPLATE-FILE</i></dt> 
<dd>Sets the name of the template file to use.</dd> 
<dt><b>-t </b><i>TEMPLATE-NAME</i></dt> 
<dd>Defines the name of the template to use instead of the &quot;default&quot;.</dd> 
<dt><b>-V</b></dt> 
<dd>Print program version, compilation settings, and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Increases output verbosity level.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>POUNDCTL_CONF</b></dt> 
<dd>Alternative name for the default configuration file. Unless absolute, the file is searched in the user home directory. Empty value restores built-in defaults.</dd> 
<dt><b>POUND_TMPL_PATH</b></dt> 
<dd>Overrides the template search path. The value is a column-delimited list of directories or file names. To locate the template file, the path is scanned left-to right. If an element is a regular file name (or a hard or symbolic link to a regular file), <b>poundctl</b> tries to open that file. If an element is a directory name, the program tries to open the file <b>poundctl.tmpl</b> in that directory. If opening succeeds, further scanning stops and templates are read from that file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pound/">pound</a></b>(8), <b>poundctl.tmpl</b>(5).</p> <h2>AUTHOR</h2>
<p>Written by Robert Segall, Apsis GmbH, and Sergey Poznyakoff.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gray@gnu.org&gt;. You may also use github issue tracker at https://github.com/graygnuorg/pound/issues.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2010 Apsis GmbH. <br/> Copyright © 2018–2026 Sergey Poznyakoff</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
