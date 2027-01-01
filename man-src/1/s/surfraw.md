---
title: "surfraw(1)"
name: "surfraw"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surfraw/"
description: "surfraw – a fast unix command line interface to WWW services"
---

<p>surfraw – a fast unix command line interface to WWW services</p> <h2>SYNOPSIS</h2>
<pre><code>surfraw elviname [options] search words ...
sr elviname [options] search words ...
sr -elvi
sr [options] bookmark [search words]</code></pre><h2>DESCRIPTION</h2>
<p>Surfraw provides a fast unix command line interface to a variety of popular WWW search engines and other artifacts of power. It reclaims google, altavista, dejanews, freshmeat, research index, slashdot and many others from the false‐prophet, pox‐infested heathen lands of html‐forms, placing these wonders where they belong, deep in unix heartland, as god loving extensions to the shell.</p>

<p>Surfraw consists of a collection of <b>elvi</b>, each of which knows how to search a specific web site. To see the list of elvi type:</p>
<p> <br/> surfraw -elvi</p>
<p>Note that sr is an alias for surfraw, so that could equally be</p>
<p> <br/> sr -elvi</p>
<p>To search using an elvis use:</p>
<p> <br/> sr elviname [options] search terms..</p>
<p>For example, to search google for information on Debian ports, using the &quot;I'm feeling lucky&quot; option:</p>
<p> <br/> sr google -l debian ports</p>
 <h3>Adding the elvi to your path</h3>
<p>If you are a regular user of surfraw, you will probably get sick of typing sr or surfraw each time. You can regain the old behaviour of running the elvi directly by adding the elvi directory (/usr/lib/surfraw) to your path, either manually or using <b>surfraw-update-path(1)</b>.</p>
 <h3>Bookmarks</h3>
<p>Surfraw supports bookmarks. To add a bookmark, add it to <b>/etc/xdg/surfraw/bookmarks</b> or <b>$HOME/.config/surfraw/bookmarks</b></p>
<p>The format of the bookmarks file is simple, each bookmark is on a separate line, with the bookmark and URL separated by whitespace, eg:</p>
<p> <br/> ntk http://www.ntk.net/</p>
<p>If the url contains the string <b>%s</b>, you can specify an optional argument to the bookmark. Without an argument, only the domain will be returned. With arguments, <b>%s</b> will be replaced by the arguments. This obviates the need to create elvi for sites with very simple search options.</p>
<p>To invoke a bookmark, use &quot;surfraw bookmark&quot; or &quot;sr bookmark&quot;, and if an elvis of that name doesn't exist, it searches for a bookmark of that name instead.</p>
<p>There are some example bookmarks in /etc/xdg/surfraw/bookmarks</p>
 <h2>OPTIONS</h2>
<p>Use	<b>sr elviname -local-help</b> for elvi‐specific options.</p>
<p>The following options work with all elvi.</p>

<dl> 
<dt><b>-help</b></dt> 
<dd>Show summary of options (including elvi‐specific options).  </dd> 
<dt><b>-local-help</b></dt> 
<dd>Show elvi‐specific options.  </dd> 
<dt><b>-version</b></dt> 
<dd>Show version of program.  </dd> 
<dt><b>-browser=</b><i>EXECUTABLE</i></dt> 
<dd>Set browser (default: sensible-browser).  </dd> 
<dt><b>-elvi</b></dt> 
<dd>Display a list of other Surfraw mechanisms for conquering evil.  </dd> 
<dt><b>-escape-url-args=yes|no</b></dt> 
<dd>Apply url escaping to arguments (default: yes)  </dd> 
<dt><b>-q|-quote</b></dt> 
<dd>Bracket all arguments with &quot; characters (default: no). Note that putting quotes round arguments works now, so you can do, for example: <p> <br/> sr google foo &quot;bar baz&quot; bam</p> <p>and the quoting is passed on to the search engine</p>  </dd>
</dl> <h2>EXAMPLES</h2><p> $ sr ask why is jeeves gay? <br/> $ surfraw google -results=100 RMS, GNU, which is sinner, which is sin? <br/> $ sr austlii -method=phrase dog like <br/> $ /usr/lib/surfraw/rhyme -method=perfect Julian</p>
 <h2>CONFIGURATION</h2>
<p>Surfraw uses the XDG basedir spec (http://standards.freedesktop.org/basedir-spec/basedir-spec-0.6.html) to locate config files. The default locations are shown below, but can be modified by setting the environment variables <b>$XDG_CONFIG_HOME</b> and <b>$XDG_CONFIG_DIRS.</b> See the spec for more details.</p>
<p>Surfraw gets its configuration from three sources, in order:</p>

<dl> 
<dt>1.</dt> 
<dd>Environment variables</dd> 
<dt>2.</dt> 
<dd>/etc/xdg/surfraw/conf</dd> 
<dt>3.</dt> 
<dd>$HOME/.config/surfraw/conf  </dd>
</dl>
<p>/etc/xdg/surfraw.conf and $HOME/.config/surfraw/conf are both fragments of bourne‐shell style shell script.</p>
<p>/etc/xdg/surfraw.conf should use def and defyn to define variables. These functions set variables unless they are already set by the environment. defyn is used for boolean configuration variables, def for all others. For instance:</p>
<p> <br/> def SURFRAW_text_browser	/usr/bin/lynx <br/> defyn SURFRAW_graphical		no</p>
<p>$HOME/.config/surfraw/conf should use sh‐style entries, eg:</p>
<p> <br/> SURFRAW_text_browser=/usr/bin/lynx <br/> SURFRAW_graphical=no</p>
<p>This is because you want them to override environment variables unconditionally.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>SURFRAW_global_conf</b></dt> 
<dd>Location of global configuration file. <p>Default:</p> <p> <br/> def SURFRAW_global_conf /etc/xdg/surfraw/conf</p>  </dd> 
<dt><b>SURFRAW_conf</b></dt> 
<dd>Location of per‐user configuration file. <p>Default:</p> <p> <br/> def SURFRAW_conf $HOME/.config/surfraw/conf</p>  </dd> 
<dt><b>SURFRAW_graphical</b></dt> 
<dd>Whether to use a graphical browser. <p>Default:</p> <p>defyn SURFRAW_graphical no</p>  </dd> 
<dt><b>SURFRAW_text_browser</b></dt> 
<dd>Name/path of text browser executable. e.g. links, lynx, w3m <p>Default:</p> <p>def SURFRAW_text_browser sensible-browser</p>  </dd> 
<dt><b>SURFRAW_graphical_browser</b></dt> 
<dd>Name/path of graphical browser executable. e.g mozilla, netscape etc. <p>Default:</p> <p> <br/> def SURFRAW_graphical_browser sensible-browser</p>  </dd> 
<dt><b>SURFRAW_text_browser_args</b></dt> 
<dd>Text browser arguments, or &quot;none&quot;. <p>Default:</p> <p> <br/> def SURFRAW_text_browser_args none</p>  </dd> 
<dt><b>SURFRAW_graphical_browser_args</b></dt> 
<dd>Graphical browser arguments, or &quot;none&quot;. <p>Default:</p> <p> <br/> def SURFRAW_graphical_browser_args none</p>  </dd> 
<dt><b>SURFRAW_graphical_remote</b></dt> 
<dd>Whether to use &quot;<b>-remote openURL</b>&quot; for graphical browser. <p>Default:</p> <p> <br/> defyn SURFRAW_graphical_remote yes</p>  </dd> 
<dt><b>SURFRAW_new_window</b></dt> 
<dd>When using SURFRAW_graphical_remote, open a new window? <p>Default:</p> <p> <br/> defyn SURFRAW_new_window no</p>  </dd> 
<dt><b>SURFRAW_screen</b></dt> 
<dd> <p>Name of screen command to run.</p> <p>Default:</p> <p> <br/> def SURFRAW_screen screen</p>  </dd> 
<dt><b>SURFRAW_new_screen</b></dt> 
<dd>If surfraw is running under <a href="/docs/linux/man/1-screen/">screen</a>(1), start a new screen for each text browser invocation? <p>Default:</p> <p> <br/> defyn SURFRAW_new_screen no</p>  </dd> 
<dt><b>SURFRAW_screen_args</b></dt> 
<dd>Arguments to pass to the SURFRAW_screen command <p>Default:</p> <p> <br/> def SURFRAW_screen_args &quot;&quot;</p>  </dd> 
<dt><b>SURFRAW_quote_args</b></dt> 
<dd>Whether to &quot;quote&quot; all the arguments. <p>Default:</p> <p> <br/> defyn SURFRAW_quote_args no</p>  </dd> 
<dt><b>SURFRAW_quote_ifs</b></dt> 
<dd>Whether to re‐quote arguments if they have spaces in, ie so: <br/> sr google foo &quot;bar baz&quot; bam <br/> works as expected. <p>Default:</p> <p>defyn SURFRAW_quote_ifs yes</p>  </dd> 
<dt><b>SURFRAW_results</b></dt> 
<dd>Default number of results to return (not supported by all elvi). <p>Default:</p> <p> <br/> def SURFRAW_results 30</p>  </dd> 
<dt><b>SURFRAW_escape_url_args</b></dt> 
<dd>Whether to escape [% &quot;$%&amp;+,/:;&lt;=&gt;?@[{|}~'] characters in command line arguments subsequently used to construct a url. <p>Default:</p> <p> <br/> defyn SURFRAW_escape_url_args yes</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/lib/surfraw</b></dt> 
<dd>Location of the elvi.  </dd> 
<dt><b>${HOME}/.config/surfraw/elvi</b></dt> 
<dd>Per‐user elvi.  </dd> 
<dt><b>/etc/xdg/surfraw/conf</b></dt> 
<dd>Default system wide configuration file.  </dd> 
<dt><b>$HOME/.config/surfraw/conf</b></dt> 
<dd>Default per‐user config file  </dd> 
<dt><b>/etc/xdg/surfraw/bookmarks</b></dt> 
<dd>System wide bookmarks file.  </dd> 
<dt><b>$HOME/.config/surfraw/bookmarks</b></dt> 
<dd>Per‐user bookmarks file.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs found (or any web sites in need of surfrawizing) either via the debian bug tracking system (http://bugs.debian.org/) or to the surfraw-devel list (surfraw-devel@lists.alioth.debian.org).</p>
 <h2>SEE ALSO</h2>
<p>http://alioth.debian.org/projects/surfraw/</p>
 <h2>PROPAGANDA</h2><p>Oh Baybe <br/> I need some <br/> Deep Linking <br/> Let us go <br/> Surfin' in the raw! <br/> <br/>
</p>
<p>Read HACKING. Surfrawize the soul of your favourite internet wonder. Join the <b>S</b>hell <b>U</b>sers' <b>R</b>evolutionary <b>Fr</b>ont <b>A</b>gainst the WW<b>W</b> by submitting code. Reclaim heathen lands. Bear witness to the truth. Its love will set you free.</p>
<p>Join us on surfraw-devel@lists.alioth.debian.org</p>
 <h2>AUTHORS</h2>
<p>Originally written by Julian Assange.</p>
<p>Now maintained by the surfraw-devel team &lt;surfraw-devel@lists.alioth.debian.org&gt;.</p>
<p>See the file AUTHORS for the full list of contributors.</p>
<p>Man page by Ian Beckwith, based on the original README and an earlier man page by Christian Surchi.</p>
 <h2>COPYRIGHT</h2><p> Copyright (c) 2003-2018 The Surfraw-Devel Team <br/> &lt;surfraw-devel@lists.alioth.debian.org&gt; <br/> Copyright (c) 2000-2001 Julian Assange &lt;proff@iq.org&gt; <br/> Copyright (c) 2001 Australian Institute for Collaborative Research <br/> Copyright (c) 2000 Melbourne Institute for Advanced Study</p>
<p>The copyright holders listed above assert no rights on this release of the software ``surfraw'' and thereby explicity place this release into the into the public domain. Do what you will.</p>
