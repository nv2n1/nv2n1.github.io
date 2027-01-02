---
title: "jekyll(1)"
name: "jekyll"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jekyll/"
description: "jekyll – blog-aware, static site generator"
---

<p>jekyll – blog-aware, static site generator</p>
 <h2>USAGE</h2>
<p><b>jekyll command [</b><i>options...</i><b>]</b></p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>b, build</b></dt> 
<dd>Build the site from its sources and put the results into the destination directory.</dd> 
<dt><b>clean</b></dt> 
<dd>Remove the destination directory.</dd> 
<dt><b>docs</b></dt> 
<dd>It requires the <b>jekyll-docs</b> plugin to be installed.</dd> 
<dt><b>doctor, hyde</b></dt> 
<dd>Search site and print specific any deprecation or configuration issues.</dd> 
<dt><b>help [</b><i>COMMAND</i><b>]</b></dt> 
<dd>Show the help message, optionally for a given subcommand.</dd> 
<dt><b>import</b></dt> 
<dd>This command allows one to import blog content from various resources as markdown files into the Jekyll <i>./_post/</i> and <i>./_drafts/</i> structure. It requires the <b>jekyll-import</b> plugin to be installed.</dd> 
<dt><b>new [</b><i>PATH</i><b>]</b></dt> 
<dd>Creates a new Jekyll site scaffold in <i>PATH</i>.</dd> 
<dt><b>new-theme</b></dt> 
<dd>Creates a new Jekyll theme scaffold</dd> 
<dt><b>s, serve, server</b></dt> 
<dd>Serve the site locally.</dd>
</dl>
<p>Plugins like <b>jekyll-compose</b> can provide more commands then documented here.</p>
 <h2>OPTIONS</h2>
<p>There are some general flags to control Jekyll's behavior. The commands can be controlled further with additional options which are described in their respecitive manual pages.</p>
<dl> 
<dt><b>-s, --source [</b><i>DIR</i><b>]</b></dt> 
<dd>Source directory (defaults to <i>./</i>). This can also be set in <i>_config.yml</i> via the <b>source:</b> option.</dd> 
<dt><b>-d, --destination [</b><i>DIR</i><b>]</b></dt> 
<dd>Destination directory (defaults to <i>./_site</i>). This can also be set in <i>_config.yml</i> via the <b>destination:</b> option.</dd> 
<dt><b>-p, --plugins </b><i>PLUGINS_DIR1</i><b>[,</b><i>PLUGINS_DIR2</i><b>[,</b><i>...</i><b>]]</b></dt> 
<dd>Plugins directory (defaults to <i>./_plugins</i>).</dd> 
<dt><b>--safe</b></dt> 
<dd>Safe mode (defaults to <i>false</i>). This disables custom plugins, and ignores links. This can also be set in <i>_config.yml</i> via the <b>safe:</b> option.</dd> 
<dt><b>--layouts </b><i>DIR</i></dt> 
<dd>Layouts directory (defaults to <i>./_layouts</i>).</dd> 
<dt><b>--profile</b></dt> 
<dd>Generate a Liquid rendering profile.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help output.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the name and version</dd> 
<dt><b>-t, --trace</b></dt> 
<dd>Show the full backtrace when an error occurs.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>_config.yml</i></dt> 
<dd>The main configuration is done by default in the file <i>_config.yml</i>. This file can control both Jekyll's behavior (see <b>OPTIONS</b>) and site/theme configuration variables. If the configuration shall be split or a non-default file shall be used one can use the <b>--config</b> switch to define all configuration files.</dd>
</dl>
<p>See &lt;https://jekyllrb.com/docs/configuration/options/&gt; and &lt;https://jekyllrb.com/docs/configuration/default/&gt;.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>JEKYLL_ENV</b></dt> 
<dd>This environment variable defaults to <i>development</i> and can be checked during build via conditional statements to influence the output for example. It usually only affects the <b>build</b> and <b>serve</b> commands. The other well known value is <i>production</i>, but really any value can be assigned.</dd>
</dl>
<p>See &lt;https://jekyllrb.com/docs/configuration/environments/&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>jekyll-b</b>(1)<b>,</b> <b>jekyll-build</b>(1)<b>,</b> <b>jekyll-clean</b>(1)<b>,</b> <b>jekyll-docs</b>(1)<b>,</b> <b>jekyll-doctor</b>(1)<b>,</b> <b>jekyll-help</b>(1)<b>,</b> <b>jekyll-hyde</b>(1)<b>,</b> <b>jekyll-import</b>(1)<b>,</b> <b>jekyll-new</b>(1)<b>,</b> <b>jekyll-new-theme</b>(1)<b>,</b> <b>jekyll-s</b>(1)<b>,</b> <b>jekyll-serve</b>(1)<b>,</b> <b>jekyll-server</b>(1)<b>,</b></p>
<p>There is extensive documentation at &lt;https://jekyllrb.com/docs/&gt;.</p>
 <h2>AUTHOR</h2>
<p>This manual page was originally written by <b>Youhei SASAKI</b> &lt;uwabami@gfd-dennou.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was later updated by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt;</p>
