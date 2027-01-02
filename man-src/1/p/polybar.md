---
title: "polybar(1)"
name: "polybar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polybar/"
description: "polybar – A fast and easy-to-use tool status bar"
---

<p>polybar – A fast and easy-to-use tool status bar</p> <h2>SYNOPSIS</h2>
<pre><code>polybar [OPTIONS]... [BAR]</code></pre><h2>DESCRIPTION</h2>
<p>Polybar aims to help users build beautiful and highly customizable status bars for their desktop environment, without the need of having a black belt in shell scripting. If the <i>BAR</i> argument is not provided and the configuration file only contains one bar definition, polybar will display this bar.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help text and exit</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display build details and exit</dd>
</dl><dl> 
<dt><b>-l, --log=LEVEL</b></dt> 
<dd> <pre>Set the logging verbosity (default: <b>notice</b>)
<i>LEVEL</i> is one of: error, warning, notice, info, trace</pre>  </dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Be quiet (will override -l)</dd>
</dl><dl> 
<dt><b>-c, --config=FILE</b></dt> 
<dd>Specify the path to the configuration file. By default, the configuration file is loaded from:</dd>
</dl> <ul> <li><b>$XDG_CONFIG_HOME/polybar/config</b></li> <li><b>$XDG_CONFIG_HOME/polybar/config.ini</b></li> <li><b>$HOME/.config/polybar/config</b></li> <li><b>$HOME/.config/polybar/config.ini</b></li> <li><b>$XDG_CONFIG_DIRS/polybar/config.ini</b></li> <li><b>/etc/xdg/polybar/config.ini</b> (only if <b>XDG_CONFIG_DIRS</b> is not set)</li> <li><b>/etc/polybar/config.ini</b></li>
</ul>
<dl> 
<dt><b>-r, --reload</b></dt> 
<dd>Reload the application when the config file has been modified</dd>
</dl><dl> 
<dt><b>-d, --dump=PARAM</b></dt> 
<dd>Print the value of the specified parameter <i>PARAM</i> in bar section and exit</dd>
</dl><dl> 
<dt><b>-m, --list-monitors</b></dt> 
<dd> <pre>Print list of available monitors and exit.
If some monitors are cloned, this will exclude all but one of them.
If polybar was compiled with RandR monitor support, only monitors are listed and not physical outputs.</pre>  </dd>
</dl><dl> 
<dt><b>-M, --list-all-monitors</b></dt> 
<dd> <pre>Print list of all available monitors and exit.
This includes cloned monitors as well as both physical outputs and RandR monitors (if supported).
Only the names listed here can be used as monitor names in polybar.</pre>  </dd>
</dl><dl> 
<dt><b>-w, --print-wmname</b></dt> 
<dd>Print the generated <i>WM_NAME</i> and exit</dd>
</dl><dl> 
<dt><b>-s, --stdout</b></dt> 
<dd>Output the data to stdout instead of drawing it to the X window</dd>
</dl><dl> 
<dt><b>-p, --png=FILE</b></dt> 
<dd>Save png snapshot to <i>FILE</i> after running for 3 seconds</dd>
</dl><h2>AUTHORS</h2>
<pre>Polybar was created by Michael Carlberg and is currently maintained by Patrick Ziegler.
Contributors can be listed on GitHub.</pre>
 <h2>REPORTING BUGS</h2>
<p>Report issues on GitHub &lt;&lt;https://github.com/polybar/polybar&gt;&gt;</p> <h2>SEE ALSO</h2>
<p><b>polybar-msg</b>(1), <b>polybar</b>(5)</p>
<pre>Full documentation at: &lt;&lt;https://github.com/polybar/polybar&gt;&gt;
Project wiki: &lt;&lt;https://github.com/polybar/polybar/wiki&gt;&gt;</pre>
 <h2>Copyright</h2>
<p>2016-2026, Michael Carlberg &amp; contributors</p>
