---

title: "nicotine(1)"
name: "nicotine"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nicotine/"
description: "nicotine – graphical client for the Soulseek peer-to-peer network"
---

<p>nicotine – graphical client for the Soulseek peer-to-peer network</p>
 <h2>SYNOPSIS</h2>
<pre><code>nicotine [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Nicotine+</b> is a graphical application that allows users to interact with the Soulseek peer-to-peer network.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> &lt;file&gt;</i><b>, --config=</b><i>&lt;file&gt;</i></dt> 
<dd>Use &lt;file&gt; as configuration file. If &lt;file&gt; does not exists a new empty configuration file will be created.</dd> 
<dt><b>-u</b><i> &lt;dir&gt;</i><b>, --user-data=</b><i>&lt;dir&gt;</i></dt> 
<dd>Use &lt;dir&gt; as directory for user data and plugins. If &lt;dir&gt; does not exists a new empty directory will be created.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show command help and exit.</dd> 
<dt><b>-s, --hidden</b></dt> 
<dd>Start the program without showing window.</dd> 
<dt><b>-b</b><i> &lt;ip&gt;</i><b>, --bindip=</b><i>&lt;ip&gt;</i></dt> 
<dd>Bind sockets to the given &lt;ip&gt; (useful for VPN).</dd> 
<dt><b>-l</b><i> &lt;port&gt;</i><b>, --port=</b><i>&lt;port&gt;</i></dt> 
<dd>Listen on the given port. Overrides the port range configuration.</dd> 
<dt><b>-r, --rescan</b></dt> 
<dd>Rescan shared files.</dd> 
<dt><b>-n, --headless</b></dt> 
<dd>Start the program in headless mode (no GUI).</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version number and exit.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The regular exit status of the program is 0. <br/> If required dependencies are not present, the exit status is 1. <br/> If the given list of arguments cannot be parsed, the exit status is 2.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>~/.config/nicotine/config</i></dt> 
<dd>The configuration file.</dd> 
<dt><i>~/.local/share/nicotine/</i></dt> 
<dd>Other personal files such as downloads, shares and logs.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are available when running the program.</p>
<dl> 
<dt>NICOTINE_GTK_VERSION</dt> 
<dd>The major GTK version to use, if installed. Possible values are 4 or 3.</dd> 
<dt>NICOTINE_LIBADWAITA</dt> 
<dd>Whether to enable libadwaita (GNOME theme), if installed. Possible values are 1 or 0.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Nicotine+ Team &lt;https://nicotine-plus.org/&gt;</p>
