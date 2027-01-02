---
title: "profanity-plugins(1)"
name: "profanity-plugins"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-plugins/"
description: "/plugins – the Profanity /plugins command."
---

<p>/plugins – the Profanity /plugins command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage plugins. Passing no arguments lists installed plugins and global plugins which are available for local installation. Global directory for Python plugins is /usr/local/share/profanity/plugins and for C Plugins is /usr/local/lib64/profanity/plugins.</p>
 <h2>SYNOPSIS</h2>
<p>/plugins</p><p>/plugins install [&lt;path or URL&gt;]</p><p>/plugins update [&lt;path or URL&gt;]</p><p>/plugins uninstall [&lt;plugin&gt;]</p><p>/plugins unload [&lt;plugin&gt;]</p><p>/plugins load [&lt;plugin&gt;]</p><p>/plugins reload [&lt;plugin&gt;]</p><p>/plugins python_version</p><h2>ARGUMENTS</h2>
<p><b>install [&lt;path or URL&gt;]</b></p>
<p>Install a plugin, or all plugins found in a directory (recursive), or download and install plugin (plugin name is based on basename). And loads it/them.</p>
<p><b>update [&lt;path or URL&gt;]</b></p>
<p>Uninstall and then install the plugin. Plugin name to update is basename.</p>
<p><b>uninstall [&lt;plugin&gt;]</b></p>
<p>Uninstall a plugin.</p>
<p><b>load [&lt;plugin&gt;]</b></p>
<p>Load a plugin that already exists in the plugin directory, passing no argument loads all found plugins. It will be loaded upon next start too unless unloaded.</p>
<p><b>unload [&lt;plugin&gt;]</b></p>
<p>Unload a loaded plugin, passing no argument will unload all plugins.</p>
<p><b>reload [&lt;plugin&gt;]</b></p>
<p>Reload a plugin, passing no argument will reload all plugins.</p>
<p><b>python_version</b></p>
<p>Show the Python interpreter version.</p>
 <h2>EXAMPLES</h2>
<p>/plugins install /home/steveharris/Downloads/metal.py</p>

<p>/plugins install https://raw.githubusercontent.com/profanity-im/profanity-plugins/master/stable/sounds.py</p>

<p>/plugins update /home/steveharris/Downloads/metal.py</p>

<p>/plugins update https://raw.githubusercontent.com/profanity-im/profanity-plugins/master/stable/sounds.py</p>

<p>/plugins uninstall browser.py</p>

<p>/plugins load browser.py</p>

<p>/plugins unload say.py</p>

<p>/plugins reload wikipedia.py</p>
