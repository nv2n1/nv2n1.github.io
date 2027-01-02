---
title: "Munin::Plugin(3)"
name: "munin-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-plugin/"
description: "Munin::Plugin – Utility functions for Perl Munin plugins."
---

<p>Munin::Plugin – Utility functions for Perl Munin plugins.</p> <h3>Usage</h3>
<pre>  use lib $ENV{'MUNIN_LIBDIR'};
  use Munin::Plugin;
</pre>
<p>If your Munin installation predates the MUNIN_* environment variables (introduced in 1.3.3) you can put this in your plugin configuration:</p>

<pre>  [*]
      env.MUNIN_PLUGSTATE /var/lib/munin-node/plugin-state
      env.MUNIN_LIBDIR /usr/share/munin
</pre>
<p>IF, indeed that is the munin plugin state directory. The default install directory for Munin::Plugin is in Perl's module search path, the &quot;use lib&quot; is there for the cases where this is not so, and the variable needs to be set to stop Perl from complaining.</p>
<p>The module exports these functions: clean_fieldname, set_state_name, save_state, restore_state, tail_open, tail_close.</p> <h3>Variables</h3>
<p>The module instantiates a number of variables in the $Munin::Plugin scope. None of these are exported, and they must be referenced by the full names shown here.</p>
<p><i>$Munin::Plugin::me</i><i></i></p>
<p>The name of the plugin without any prefixing directory names and so on. Same as &quot;basename $0&quot; in a shell. It is a very good idea to use this in warning and/or error messages so that the logs show clearly what plugin the error message comes from.</p>
<p><i>$Munin::Plugin::pluginstatedir</i><i></i></p>
<p>Identical to the environment variable MUNIN_PLUGSTATE (available since Munin 1.3.3)</p>
<p>You can use this if you need to save several different state files. But there is also a function to change the state file name so the state file support functions can be used for several state files.</p>
<p>If its value cannot be determined the plugin will be aborted at once with an explanatory message. The most likely causes are:</p>
<ul> <li>You are running the plugin directly and not from munin-node or munin-run;</li> <li>Your munin-node is too old;</li> <li>munin-node was installed incorrectly.</li>
</ul>
<p>The two last points can be worked around by the plugin configuration shown at the beginning of this document.</p>
<p><i>$Munin::Plugin::statefile</i><i></i></p>
<p>The automatically calculated name for the plugins state file. The name is supplied by munin-node or munin-run (in the MUNIN_STATEFILE environment variable). The file name contains the plugin name and the IP address of the munin-master the node is talking to (munin-run leaves the master part blank). This enables stateful plugins that calculate gauges and assume a 5 minute run interval to work correctly in setups with multiple masters (this is not a uncommon way to set up Munin).</p>
<p>To change the value of this please use the set_state_name($) procedure (see below).</p>
<p><i>$Munin::Plugin::DEBUG</i><i></i></p>
<p>Set to true if the plugin should emit debug output. There are some (but not many) debug print statements in the Module as well, which all obey this variable. Set from the MUNIN_DEBUG environment variable. Defaults to false (0).</p> <h3>Functions</h3>
<p><i>$fieldname</i><i> = clean_fieldname($input_fieldname)</i></p>
<p>Munin plugin field names are restricted with regards to what characters they may use: The characters must be &quot;[a-zA-Z0-9_]&quot;, while the first character must be &quot;[a-zA-Z_]&quot;. To satisfy these demands the function replaces illegal characters with a '_'.</p>
<p>See also &lt;http://munin-monitoring.org/wiki/notes_on_datasource_names&gt;</p>
<p><i>set_state_name($statefile_name)</i></p>
<p>Override the default statefile name. This only modifies the filename part, not the directory name. The function unconditionally appends &quot;-$MUNIN_MASTER_IP&quot; to the file name to support multiple masters as described in the documentation for the statefile variable (above).</p>
<p>Calling this function is not normally needed and is not recommended.</p>
<p><i>save_state(@state_vector)</i></p>
<p>Save the passed state vector to the state file appropriate for the plugin. The state vector should contain only strings (or numbers), and absolutely no objects or references. The strings may contain newlines without ill effect.</p>
<p>If the file cannot be opened for writing the plugin will be aborted.</p>
<p>The state file name is determined automatically based on the name of the process we're running as. See $Munin::Plugin::me, $Munin::Plugin::statefile and set_state_name above about the file name.</p>
<p>The file will contain a starting line with a magic number so that the library can see the difference between an actual state file and a file containing rubbish. Currently this magic number is '%MUNIN-STATE1.0\n'. Files with this magic number will contain the vector verbatim with \r, \n and % URL encoded.</p>
<p>The function takes security precautions, like protesting fatally if the state file is a symbolic link (symbolic link overwriting can have unfortunate security ramifications).</p>
<p><i>@state_vector</i><i> = </i><b><i>restore_state()</i></b><i></i></p>
<p>Read state from the state file written by save_state(@). If everything is OK the state vector will be returned.</p>
<p>undef will be returned if the file cannot be opened. Likewise if it does not have a recognized magic number (in this case a warning will also be printed, which will appear in the munin-node logs).</p>
<p><i>($warning, </i><i>$critical</i><i>) = get_thresholds($field, [$warning_env, [$critical_env]])</i></p>
<p>Look up the thresholds for the specified field from the environment variables named after the field: &quot;$field_warning&quot; and &quot;$field_critical&quot;. Return their values. If there are no $field_warning or $field_critical values then look for the variables &quot;warning&quot; and &quot;critical&quot; and return those values if any.</p>
<p>If the second and/or third arguments are specified then they will be used to specify the name of variables giving the the warning and critical levels.</p>
<p>If no values are found for a threshold then undef is returned.</p>
<p><i>print_thresholds($field, [$warning_env, [$critical_env]])</i></p>
<p>If $field has warning or critical thresholds set for it, prints them in the default fashion (eg. 'field.warning 42').</p>
<p>See get_thresholds for an explanation of the arguments.</p>
<p><i>adjust_threshold($threshold, </i><i>$base</i><i>)</i></p>
<p>If $threshold contains % signs, return a new threshold with adjusted values for these percentages against $base.</p>
<p><i>($file_handle,$rotated) = tail_open($file_name, </i><i>$position</i><i>)</i></p>
<p>Open the file and seek to the given position. If this position is beyond the end of the file the function assumes that the file has been rotated, and the file position will be at the start of the file.</p>
<p>If the file is opened OK the function returns a tuple consisting of the file handle and a file rotation indicator. $rotated will be 1 if the file has been rotated and 0 otherwise. Also, if the file was rotated a warning is printed (only in debug mode, this can be found in the munin-node log or seen in the terminal when using munin-run).</p>
<p>At this point the plugin can read from the file with &lt;$file_handle&gt; in loop as usual until EOF is encountered.</p>
<p>If the file cannot be stat'ed &quot;(undef,undef)&quot; is returned. If the file cannot be opened for reading the plugin is aborted with a error in the interest of error-obviousness.</p>
<p><i>$position</i><i> = tail_close($file_handle)</i></p>
<p>Close the the file and return the current position in the file. This position can be stored in a state file until the next time the plugin runs.</p>
<p>If the &quot;close&quot; system call fails, a warning will be printed (which can be found in the munin-node log or seen when using munin-run).</p>
<p><i>$string</i><i> = scaleNumber($number, </i><i>$unit</i><i>, </i><i>$ifZero</i><i>, </i><i>$format</i><i>);</i></p>
<p>Returns a string representation of the given number scaled in SI prefixes such as G(iga), M(ega), and k(ilo), m(illi), u (for micro) and so on for magnitudes from 10^-24 to 10^24.</p>
<p>The $unit is the base unit for the number and is appended to the prefix.</p>
<p>The contents of $ifZero is used if the number is 0 (smaller than 10^-26), instead of any other string. In some contexts &quot;&quot; (empty string) is most appropriate and sometimes &quot;0&quot; without any scale or prefix is more appropriate.</p>
<p>$format can be any valid Perl printf format string. The default is &quot;%.1f%s%s&quot;.</p>
<p>The $format may be specified as a whole string such as &quot;The interface speed is %.1f%s%s.&quot;. In that case, $ifZero could be set to &quot;The interface is down&quot; -- some equipment uses an interface speed of 0 for a downed interface, and some don't.</p>
<p><b><i>need_multigraph()</i></b><i></i></p>
<p>Should be called at the top of all multigraph plugins.</p>
<p>Checks the current environment, and exits with appropriate output if it doesn't support multigraph plugins.</p>
<p><i>Testing</i></p>
<p>There is some test stuff in this module.</p>

<pre>  Test like this:
  MUNIN_PLUGSTATE=/var/lib/munin-node/plugin-state -e 'require &quot;Plugin.pm.in&quot;; Munin::Plugin::_test;' -- or something.
  sub _test () {
    my $pos;
    my $fh;
    my $reset;
    warn &quot;Testing tail and state file.  Press ^C to stop\n&quot;;
    do {
        $pos = undef;
        ($pos) = restore_state();
        $pos = 0 unless defined($pos);
        ($fh,$reset) = tail_open('/var/log/messages',$pos);
        while (&lt;$fh&gt;) {
            print;
        }
        $pos = tail_close($fh);
        print &quot;**Position is $pos\n&quot;;
        save_state($pos);
    } while sleep 1;
  }
</pre>
