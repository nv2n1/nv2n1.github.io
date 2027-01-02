---
title: "Monitoring::Plugin::Performance(3)"
name: "monitoring-plugin-performance"
section: "3"
letter: "m"
url: "/docs/linux/man/3-monitoring-plugin-performance/"
description: "Monitoring::Plugin::Performance – class for handling Monitoring::Plugin performance data."
---

<p>Monitoring::Plugin::Performance – class for handling Monitoring::Plugin performance data.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Monitoring::Plugin::Performance use_die =&gt; 1;
  # Constructor (also accepts a 'threshold' obj instead of warning/critical)
  $p = Monitoring::Plugin::Performance-&gt;new(
      label     =&gt; 'size',
      value     =&gt; $value,
      uom       =&gt; "kB",
      warning   =&gt; $warning,
      critical  =&gt; $critical,
      min       =&gt; $min,
      max       =&gt; $max,
  );
  # Parser
  @perf = Monitoring::Plugin::Performance-&gt;parse_perfstring(
      "/=382MB;15264;15269;; /var=218MB;9443;9448"
  )
  or warn("Failed to parse perfstring");
  # Accessors
  for $p (@perf) {
    printf "label:    %s\n",   $p-&gt;label;
    printf "value:    %s\n",   $p-&gt;value;
    printf "uom:      %s\n",   $p-&gt;uom;
    printf "warning:  %s\n",   $p-&gt;warning;
    printf "critical: %s\n",   $p-&gt;critical;
    printf "min:      %s\n",   $p-&gt;min;
    printf "max:      %s\n",   $p-&gt;max;
    # Special accessor returning a threshold obj containing warning/critical
    $threshold = $p-&gt;threshold;
  }
  # Perfdata output format i.e. label=value[uom];[warn];[crit];[min];[max]
  print $p-&gt;perfoutput;</code></pre><h2>DESCRIPTION</h2>
<p>Monitoring::Plugin class for handling performance data. This is a public interface because it could be used by performance graphing routines, such as nagiostat (http://nagiostat.sourceforge.net), perfparse (http://perfparse.sourceforge.net), nagiosgraph (http://nagiosgraph.sourceforge.net) or NagiosGrapher (http://www.nagiosexchange.org/NagiosGrapher.84.0.html).</p>
<p>Monitoring::Plugin::Performance offers both a parsing interface (via parse_perfstring), for turning nagios performance output strings into their components, and a composition interface (via new), for turning components into perfdata strings.</p> <h2>USE'ING THE MODULE</h2>
<p>If you are using this module for the purposes of parsing perf data, you will probably want to set use_die =&gt; 1 at use time. This forces &amp;Monitoring::Plugin::Functions::plugin_exit to call <b>die()</b> - rather than <b>exit()</b> - when an error occurs. This is then trappable by an eval. If you don't set use_die, then an error in these modules will cause your script to exit</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Monitoring::Plugin::Performance-&gt;new(%attributes)</dt> 
<dd>Instantiates a new Monitoring::Plugin::Performance object with the given attributes.</dd> 
<dt>Monitoring::Plugin::Performance-&gt;parse_perfstring($string)</dt> 
<dd>Returns an array of Monitoring::Plugin::Performance objects based on the string entered. If there is an error parsing the string - which may consists of several sets of data - will return an array with all the successfully parsed sets. <p>If values are input with commas instead of periods, due to different locale settings, then it will still be parsed, but the commas will be converted to periods.</p> </dd>
</dl> <h2>OBJECT METHODS (ACCESSORS)</h2>
<dl> 
<dt>label, value, uom, warning, critical, min, max</dt> 
<dd>These all return scalars. min and max are not well supported yet.</dd> 
<dt>threshold</dt> 
<dd>Returns a Monitoring::Plugin::Threshold object holding the warning and critical ranges for this performance data (if any).</dd> 
<dt>rrdlabel</dt> 
<dd>Returns a string based on 'label' that is suitable for use as dataset name of an RRD i.e. munges label to be 1-19 characters long with only characters [a-zA-Z0-9_]. <p>This calls $self-&gt;clean_label and then truncates to 19 characters.</p> <p>There is no guarantee that multiple N:P:Performance objects will have unique rrdlabels.</p> </dd> 
<dt>clean_label</dt> 
<dd>Returns a &quot;clean&quot; label for use as a dataset name in RRD, ie, it converts characters that are not [a-zA-Z0-9_] to _. <p>It also converts &quot;/&quot; to &quot;root&quot; and &quot;/{name}&quot; to &quot;{name}&quot;.</p> </dd> 
<dt>perfoutput</dt> 
<dd>Outputs the data in Monitoring::Plugin perfdata format i.e. label=value[uom];[warn];[crit];[min];[max].</dd>
</dl> <h2>SEE ALSO</h2>
<p>Monitoring::Plugin, Monitoring::Plugin::Threshold, https://www.monitoring-plugins.org/doc/guidelines.html</p> <h2>AUTHOR</h2>
<p>This code is maintained by the Monitoring Plugin Development Team: see https://monitoring-plugins.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Monitoring Plugin Team Copyright (C) 2006-2014 by Nagios Plugin Development Team</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
