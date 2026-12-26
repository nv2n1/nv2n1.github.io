---

title: "elinks(1)"
name: "elinks"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elinks/"
description: "elinks – lynx-like alternative character mode WWW browser"
---

<p>elinks – lynx-like alternative character mode WWW browser</p> <h2>SYNOPSIS</h2>
<pre><code>elinks [OPTION]... [URL]...</code></pre><h2>DESCRIPTION</h2>
<p><i>ELinks</i> is a text mode WWW browser, supporting colors, table rendering, background downloading, menu driven configuration interface, tabbed browsing and slim code.</p>
<p>Frames are supported. You can have different file formats associated with external viewers. mailto: and telnet: are supported via external clients.</p>
<p>ELinks can handle both local files and remote URLs. The main supported remote URL protocols are <i>HTTP</i>, <i>HTTPS</i> (with SSL support compiled in) and <i>FTP</i>. Additional protocol support exists for <i>BitTorrent</i> <i>finger</i>, <i>Gopher</i>, <i>SMB</i> and <i>NNTP</i>.</p>
<p>The homepage of <i>ELinks</i> can be found at &lt;http://elinks.cz/&gt;, where the ELinks manual is also hosted.</p> <h2>OPTIONS</h2>
<p>Most options can be set in the user interface or config file, so usually you do not need to care about them. Note that this list is roughly equivalent to the output of running ELinks with the option --long-help.</p>
<p><b>-always-load-config</b> <i>[0|1]</i> (default: 0)</p>
<p>Load config also for slave instances. Slower, but more robust.</p>
<p><b>-anonymous</b> <i>[0|1]</i> (default: 0)</p>
<p>Restricts ELinks so it can run on an anonymous account. Local file browsing, downloads, and modification of options will be disabled. Execution of viewers is allowed, but entries in the association table can't be added or modified.</p>
<p><b>-auto-submit</b> <i>[0|1]</i> (default: 0)</p>
<p>Automatically submit the first form in the given URLs.</p>
<p><b>-base-session</b> <i>&lt;num&gt;</i> (default: 0)</p>
<p>Used internally when opening ELinks instances in new windows. The ID maps to information that will be used when creating the new instance. You don't want to use it.</p>
<p><b>-bind-address</b> <i>&lt;str&gt;</i> (default: &quot;&quot;)</p>
<p>Use a specific local IP address</p>
<p><b>-bind-address-ipv6</b> <i>&lt;str&gt;</i> (default: &quot;&quot;)</p>
<p>Use a specific local IPv6 address</p>
<p><b>-colors</b> (alias for document.colors.use_document_colors)</p>
<p>Possible values 0, 1 or 2.</p>
<p><b>-config-dir</b> <i>&lt;str&gt;</i> (default: &quot;&quot;)</p>
<p>Path of the directory ELinks will read and write its config and runtime state files to instead of ~/.config/elinks. If the path does not begin with a '/' it is assumed to be relative to your <b>HOME</b> directory.</p>
<p><b>-config-dump</b></p>
<p>Print a configuration file with options set to the built-in defaults to stdout.</p>
<p><b>-config-file</b> <i>&lt;str&gt;</i> (default: &quot;elinks.conf&quot;)</p>
<p>Name of the configuration file that all configuration options will be read from and written to. It should be relative to config-dir.</p>
<p><b>-config-help</b></p>
<p>Print help for configuration options and exit.</p>
<p><b>-default-mime-type</b> (alias for mime.default_type)</p>
<p>The default MIME type used for documents of unknown type.</p>
<p><b>-default-keys</b> <i>[0|1]</i> (default: 0)</p>
<p>When set, all keybindings from configuration files will be ignored. It forces use of default keybindings and will reset user-defined ones on save.</p>
<p><b>-delete-timer-queue</b> <i>[0|1]</i> (default: 0)</p>
<p>Whether to delete timer queue under Windows. When QuickJS is enabled on Win32, you can enable this option to disable js execution timeouts.</p>
<p><b>-dump</b> <i>[0|1]</i> (default: 0)</p>
<p>Print formatted plain-text versions of given URLs to stdout.</p>
<p><b>-dump-charset</b> (alias for document.dump.codepage)</p>
<p>Codepage used when formatting dump output.</p>
<p><b>-dump-color-mode</b> (alias for document.dump.color_mode)</p>
<p>Color mode used with -dump.</p>
<p><b>-dump-width</b> (alias for document.dump.width)</p>
<p>Width of the dump output.</p>
<p><b>-eval</b></p>
<p>Specify configuration file directives on the command-line which will be evaluated after all configuration files has been read. Example usage: <b>-eval 'set protocol.file.allow_special_files = 1'</b></p>
<p><b>-force-html</b></p>
<p>Makes ELinks assume documents of unknown types are HTML. Useful when using ELinks as an external viewer from MUAs. This is equivalent to <b>-default-mime-type</b><b> text/html</b>.</p>
<p><b>-?</b>, <b>-h</b>, <b>-help</b></p>
<p>Print usage help and exit.</p>
<p><b>-localhost</b> <i>[0|1]</i> (default: 0)</p>
<p>Restricts ELinks to work offline and only connect to servers with local addresses (ie. 127.0.0.1). No connections to remote servers will be permitted.</p>
<p><b>-long-help</b></p>
<p>Print detailed usage help and exit.</p>
<p><b>-lookup</b></p>
<p>Look up specified host and print all DNS resolved IP addresses.</p>
<p><b>-no-connect</b> <i>[0|1]</i> (default: 0)</p>
<p>Run ELinks as a separate instance instead of connecting to an existing instance. Note that normally no runtime state files (bookmarks, history, etc.) are written to the disk when this option is used. See also -touch-files.</p>
<p><b>-no-home</b> <i>[0|1]</i> (default: 0)</p>
<p>Disables creation and use of files in the user specific home configuration directory (~/.config/elinks). It forces default configuration values to be used and disables saving of runtime state files.</p>
<p><b>-no-libevent</b> <i>[0|1]</i> (default: 0)</p>
<p>Disables libevent.</p>
<p><b>-no-numbering</b> (alias for document.dump.numbering)</p>
<p>Prevents printing of link number in dump output.</p><p>Note that this really affects only -dump, nothing else.</p> <p><b>-no-references</b> (alias for document.dump.references)</p>
<p>Prevents printing of references (URIs) of document links in dump output.</p><p>Note that this really affects only -dump, nothing else.</p> <p><b>-remote</b></p>
<p>Control a remote ELinks instance by passing commands to it. The option takes an additional argument containing the method which should be invoked and any parameters that should be passed to it. For ease of use, the additional method argument can be omitted in which case any URL arguments will be opened in new tabs in the remote instance.</p><p>Following is a list of the supported methods:</p>

<p>•<b>ping()</b>: look for a remote instance</p>

<p>•<b>openURL()</b>: prompt URL in current tab</p>

<p>•<b>openURL(</b><b></b><i>URL</i><b>)</b>: open URL in current tab</p>

<p>•<b>openURL(</b><b></b><i>URL</i><b>, </b><b>new-tab</b><b>)</b>: open URL in new tab</p>

<p>•<b>openURL(</b><b></b><i>URL</i><b>, </b><b>new-window</b><b>)</b>: open URL in new window</p>

<p>•<b>addBookmark(</b><b></b><i>URL</i><b>, title)</b>: bookmark URL with title</p>

<p>•<b>infoBox(</b><b></b><i>text</i><b>)</b>: show text in a message box</p>

<p>•<b>reload()</b>: reload the document in the current tab</p>

<p>•<b>search(string)</b>: search in the current tab</p>

<p>•<b>xfeDoCommand(</b><b>openBrowser</b><b>)</b>: open new window</p> <p><b>-session-ring</b> <i>&lt;num&gt;</i> (default: 0)</p>
<p>ID of session ring this ELinks session should connect to. ELinks works in so-called session rings, whereby all instances of ELinks are interconnected and share state (cache, bookmarks, cookies, and so on). By default, all ELinks instances connect to session ring 0. You can change that behaviour with this switch and form as many session rings as you want. Obviously, if the session-ring with this number doesn't exist yet, it's created and this ELinks instance will become the master instance (that usually doesn't matter for you as a user much).</p><p>Note that you usually don't want to use this unless you're a developer and you want to do some testing - if you want the ELinks instances each running standalone, rather use the -no-connect command-line option. Also note that normally no runtime state files are written to the disk when this option is used. See also -touch-files.</p> <p><b>-source</b> <i>[0|1]</i> (default: 0)</p>
<p>Print given URLs in source form to stdout.</p>
<p><b>-terminfo</b> <i>[0|1]</i> (default: 0)</p>
<p>When enabled, terminfo ncurses functions will be used instead of hardcoded sequences.</p>
<p><b>-test</b> <i>[0|1]</i> (default: 0)</p>
<p>When enabled, helps to test js.</p>
<p><b>-touch-files</b> <i>[0|1]</i> (default: 0)</p>
<p>When enabled, runtime state files (bookmarks, history, etc.) are written to disk, even when -no-connect or -session-ring is used. The option has no effect if not used in conjunction with any of these options.</p>
<p><b>-verbose</b> <i>&lt;num&gt;</i> (default: 1)</p>
<p>The verbose level controls what messages are shown at start up and while running:</p>
<p>•0 means only show serious errors</p>

<p>•1 means show serious errors and warnings</p>

<p>•2 means show all messages</p> <p><b>-version</b></p>
<p>Print ELinks version information and exit.</p>
<p>Generated using output from ELinks version 0.19.1.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>COMSPEC, SHELL</p>
<p>The shell used for File -&gt; OS Shell on DOS/Windows and UNIX, respectively.</p>
<p>EDITOR</p>
<p>The program to use for external editor (when editing textareas).</p>
<p>ELINKS_CONFDIR</p>
<p>If set the location of the directory containing configuration files. If not set see below.</p>
<p>XDG_CONFIG_HOME</p>
<p>The location of the directory containing configuration files. If set configuration files are located in $XDG_CONFIG_HOME/elinks/. Otherwise in ~/.config/elinks/.</p>
<p>ELINKS_TWTERM, LINKS_TWTERM</p>
<p>The command to run when selecting File -&gt; New window and if TWDISPLAY is defined (default twterm -e).</p>
<p>ELINKS_XTERM, LINKS_XTERM</p>
<p>The command to run when selecting File -&gt; New window and if DISPLAY is defined (default xterm -e).</p>
<p>FTP_PROXY, HTTP_PROXY, HTTPS_PROXY</p>
<p>The host to proxy the various protocol traffic through.</p>
<p>NO_PROXY</p>
<p>A comma separated list of URLs which should not be proxied.</p>
<p>HOME</p>
<p>The path to the users home directory. Used when expanding ~/.</p>
<p>WWW_HOME</p>
<p>Homepage location (as in <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1)).</p> <h2>FILES</h2>
<p>Configuration files controlled by ELinks are located in the user configuration directory, defaulting to <i>~/.config/elinks/</i>. In addition to the files listed below, a user defined CSS stylesheet can be defined using the <i>document.css.stylesheet</i> option.</p>
<p>@sysconfdir@/elinks.conf</p>
<p>Site-wide configuration file.</p>
<p>~/.config/elinks/elinks.conf</p>
<p>Per-user config file, loaded after site-wide configuration.</p>
<p>~/.config/elinks/bookmarks</p>
<p>Bookmarks file.</p>
<p>~/.config/elinks/cookies</p>
<p>Cookies file.</p>
<p>~/.config/elinks/exmodehist</p>
<p>Exmode history file.</p>
<p>~/.config/elinks/formhist</p>
<p>Form history file.</p>
<p>~/.config/elinks/globhist</p>
<p>History file containing most recently visited URLs.</p>
<p>~/.config/elinks/gotohist</p>
<p>GoTo URL dialog history file.</p>
<p>~/.config/elinks/hooks.{js,lua,pl,py,rb,scm}</p>
<p>Browser scripting hooks.</p>
<p>~/.config/elinks/searchhist</p>
<p>Search history file.</p>
<p>~/.config/elinks/socket</p>
<p>Internal <i>ELinks</i> socket for communication between its instances.</p>
<p>~/.mailcap, /etc/mailcap</p>
<p>Mappings of MIME types to external handlers.</p>
<p>~/.mime.types, /etc/mime.types</p>
<p>Mappings of file extensions to MIME types.</p> <h2>BUGS</h2>
<p>Please report any other bugs you find to the either the ELinks mailing list at &lt;elinks-users@linuxfromscratch.org&gt; or if you prefer enter them into the bug tracking system &lt;http://bugzilla.elinks.cz/&gt;. More information about how to get in contact with developers and getting help can be found on the community page &lt;http://elinks.cz/community.html&gt;.</p> <h2>LICENSE</h2>
<p><i>ELinks</i> is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt; as published by the Free Software Foundation; version 2 of the License.</p> <h2>AUTHORS</h2>
<p>The <i>Links</i> browser - on which <i>ELinks</i> is based - was written by Mikulas Patocka &lt;mikulas@artax.karlin.mff.cuni.cz&gt;. <i>ELinks</i> was written by Petr Baudis &lt;pasky@ucw.cz&gt;. See file AUTHORS in the source tree for a list of people contributing to this project.</p>
<p>This manual page was written by Peter Gervai &lt;grin@tolna.net&gt;, using excerpts from a (yet?) unknown <i>Links</i> fan for the <i>Debian GNU/Linux system</i> (but may be used by others). Contributions from Francis A. Holop. Extended, clarified and made more up-to-date by Petr Baudis &lt;pasky@ucw.cz&gt;. Updated by Zas &lt;zas@norz.org&gt;. The conversion to Asciidoc and trimming was done by Jonas Fonseca &lt;fonseca@diku.dk&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-elinkskeys/">elinkskeys</a></b>(5), <b><a href="/docs/linux/man/5-elinks-conf/">elinks.conf</a></b>(5), <b>links</b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1)</p>
