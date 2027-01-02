---
title: "kitten-themes(1)"
name: "kitten-themes"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-themes/"
description: "kitten-themes – Manage kitty color schemes easily"
---

<p>kitten-themes - Manage kitty color schemes easily</p> <h2>Overview</h2>
<p>The themes kitten allows you to easily change color themes, from a collection of over three hundred pre-built themes available at kitty-themes &lt;https://github.com/kovidgoyal/kitty-themes&gt;. To use it, simply run:</p> 
<pre>kitten themes
</pre>
<p>The kitten allows you to pick a theme, with live previews of the colors. You can choose between light and dark themes and search by theme name by just typing a few characters from the name.</p>
<p>The kitten maintains a list of recently used themes to allow quick switching.</p>
<p>If you want to restore the colors to default, you can do so by choosing the <b>Default</b> theme.</p>
<p>Added in version 0.23.0: The themes kitten</p>
 <h2>How it works</h2>
<p>A theme in kitty is just a <b>.conf</b> file containing kitty settings. When you select a theme, the kitten simply copies the <b>.conf</b> file to <b>~/.config/kitty/current-theme.conf</b> and adds an include for <b>current-theme.conf</b> to <b>kitty.conf</b>. It also comments out any existing color settings in <b>kitty.conf</b> so they do not interfere.</p>
<p>Once that's done, the kitten sends kitty a signal to make it reload its config.</p>
<p><b>Note:</b></p> <p>If you want to have some color settings in your <b>kitty.conf</b> that the theme kitten does not override, move them into a separate conf file and <b>include</b> it into kitty.conf. The include should be placed after the inclusion of <b>current-theme.conf</b> so that the settings in it override conflicting settings from <b>current-theme.conf</b>.</p><h2>Change color themes automatically when the os switches between light and dark</h2>
<p>Added in version 0.38.0.</p>

<p>You can have kitty automatically change its color theme when the OS switches between dark, light and no-preference modes. In order to do this, run the theme kitten as normal and at the final screen select the option to save your chosen theme as either light, dark, or no-preference. Repeat until you have chosen a theme for each of the three modes. Then, once you restart kitty, it will automatically use your chosen themes depending on the OS color scheme.</p>
<p>This works by creating three files: <b>dark-theme.auto.conf</b>, <b>light-theme.auto.conf</b> and <b>no-preference-theme.auto.conf</b> in the kitty config directory. When these files exist, kitty queries the OS for its color scheme and uses the appropriate file. Note that the colors in these files override all other colors, and also all background image settings, even those specified using the <b>kitty --override</b> command line flag. kitty will also automatically change colors when the OS color scheme changes, for example, during night/day transitions.</p>
<p>When using these colors, you can still dynamically change colors, but the next time the OS changes its color mode, any dynamic changes will be overridden.</p>
<p><b>Note:</b></p> <p>On the GNOME desktop, the desktop reports the color preference as no-preference when the &quot;Dark style&quot; is not enabled. So use <b>no-preference-theme.auto.conf</b> to select colors for light mode on GNOME. You can manually enable light style with <b>gsettings set org.gnome.desktop.interface color-scheme prefer-light</b> in which case GNOME will report the color scheme as light and kitty will use <b>light-theme.auto.conf</b>.</p><h2>Using your own themes</h2>
<p>You can also create your own themes as <b>.conf</b> files. Put them in the <b>themes</b> sub-directory of the kitty config directory, usually, <b>~/.config/kitty/themes</b>. The kitten will automatically add them to the list of themes. You can use this to modify the builtin themes, by giving the conf file the name <b>Some theme name.conf</b> to override the builtin theme of that name. Here, <b>Some theme name</b> is the actual builtin theme name, not its file name. Note that after doing so you have to run the kitten and choose that theme once for your changes to be applied.</p> <h2>Contributing new themes</h2>
<p>If you wish to contribute a new theme to the kitty theme repository, start by going to the kitty-themes &lt;https://github.com/kovidgoyal/kitty-themes&gt; repository. Fork it &lt;https://docs.github.com/en/get-started/quickstart/fork-a-repo&gt;, and use the file <b>template.conf</b> as a template when creating your theme. Once you are satisfied with how it looks, submit a pull request &lt;https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request&gt; to have your theme merged into the kitty-themes &lt;https://github.com/kovidgoyal/kitty-themes&gt; repository, which will make it available in this kitten automatically.</p> <h2>Changing the theme non-interactively</h2>
<p>You can specify the theme name as an argument when invoking the kitten to have it change to that theme instantly. For example:</p> 
<pre>kitten themes --reload-in=all Dimmed Monokai
</pre>
<p>Will change the theme to <b>Dimmed Monokai</b> in all running kitty instances. See below for more details on non-interactive operation.</p> <h2>Source code for themes</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/themes&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten themes [options] [theme name to switch to]
</pre>
<p>Change the kitty theme. If no theme name is supplied, run interactively, otherwise change the current theme to the specified theme name.</p> <h3>Options</h3> <dl> 
<dt><b>--cache-age &lt;CACHE_AGE&gt;</b></dt> 
<dd>Check for new themes only after the specified number of days. A value of zero will always check for new themes. A negative value will never check for new themes, instead raising an error if a local copy of the themes is not available. Default: <b>1</b></dd>
</dl><dl> 
<dt><b>--reload-in &lt;RELOAD_IN&gt;</b></dt> 
<dd>By default, this kitten will signal only the parent kitty instance it is running in to reload its config, after making changes. Use this option to instead either not reload the config at all or in all running kitty instances. Note that if you have config autoreload enabled in kitty.conf (it is enabled by default) then <b>parent</b> is the same as <b>all</b>, since all kitty instances will detect the config file change and reload automatically. Default: <b>parent</b> Choices: <b>all</b>, <b>none</b>, <b>parent</b></dd>
</dl><dl> 
<dt><b>--dump-theme [=no]</b></dt> 
<dd>When running non-interactively, dump the specified theme to STDOUT instead of changing kitty.conf. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--config-file-name &lt;CONFIG_FILE_NAME&gt;</b></dt> 
<dd>The name or path to the config file to edit. Relative paths are interpreted with respect to the kitty config directory. By default the kitty config file, kitty.conf is edited. This is most useful if you add <b>include themes.conf</b> to your kitty.conf and then have the kitten operate only on <b>themes.conf</b>, allowing <b>kitty.conf</b> to remain unchanged. Default: <b>kitty.conf</b></dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
