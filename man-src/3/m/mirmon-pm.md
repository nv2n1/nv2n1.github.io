---
title: "mirmon.pm(3)"
name: "mirmon-pm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mirmon-pm/"
description: "Mirmon – OO interface for mirmon objects"
---

<p>Mirmon – OO interface for mirmon objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mirmon ;
  $m = Mirmon -&gt; new ( [ $path-to-config ] )
  $conf  = $m -&gt; conf  ; # a Mirmon::Conf object
  $state = $m -&gt; state ; # the mirmon state
  for my $url ( keys %$state )
    { $mirror = $state -&gt; { $url } ; # a Mirmon::Mirror object
      $mail = $mirror -&gt; mail ;      # contact address
      $mirror -&gt; age ( time ) ;      # set mirror age
    }</code></pre><p>Many class and object methods can be used to get or set attributes :</p><pre><code>  $object -&gt; attribute           # get an atttibute
  $object -&gt; attribute ( $attr ) # set an atttibute</code></pre><h2>Mirmon class methods</h2>
<dl> 
<dt><b>new ( [$path] )</b></dt> 
<dd>Create a Mirmon object from a config file found in $path, or (by default) in the default list of possible config files. Related objects (config, state) are created and initialised.</dd> 
<dt>verbosity</dt> 
<dd>Mirmon always reports errors. Normally it only reports changes (inserts/deletes) found in the mirror_list ; in <i>quiet</i> mode, it doesn't. In <i>verbose</i> mode, it reports progress: the startup and finishing of probes.  <pre>  Mirmon::verbose ( [ $bool ] ) # get/set verbose
  Mirmon::quiet   ( [ $bool ] ) # get/set quiet
  Mirmon::debug   ( [ $bool ] ) # get/set debug
    </pre> </dd>
</dl> <h2>Mirmon object methods</h2>
<dl> 
<dt><b>conf</b></dt> 
<dd>Returns Mirmon's Mirmon::Conf object.</dd> 
<dt><b>state</b></dt> 
<dd>Returns a hashref &quot;{ url =&gt; mirror, ... }&quot;, where <i>url</i> is as specified in the mirror list and <i>mirror</i> is a Mirmon::Mirror object.</dd> 
<dt><b>regions</b></dt> 
<dd>Returns a hashref &quot;{ country_code =&gt; country_name, ... }&quot;.</dd> 
<dt><b>config_list</b></dt> 
<dd>Returns the list of default locations for config files.</dd> 
<dt><b>get_dates ( </b><b>$get</b><b> [, </b><b><i>$URL</i></b><b>] )</b></dt> 
<dd>Probes all mirrors if $get is &quot;all&quot; ; or a subset if $get is &quot;update&quot; ; or only <i>$URL</i> if $get is &quot;url&quot;.</dd>
</dl> <h2>Mirmon::Conf object methods</h2>
<p>A Mirmon::Conf object represents a mirmon conguration. It is normally created by <i>Mirmon::new()</i>. A specified (or default) config file is read and interpreted.</p>
<dl> 
<dt>attribute methods</dt> 
<dd>For every config file entry, there is an attribute method : <b>web_page</b>, <b>state</b>, <b>countries</b>, <b>mirror_list</b>, <b>probe</b>, <b>project_name</b>, <b>project_url</b>, <b>icons</b>, <b>project_logo</b>, <b>timeout</b>, <b>max_probes</b>, <b>min_poll</b>, <b>max_poll</b>, <b>min_sync</b>, <b>max_sync</b>, <b>list_style</b>, <b>put_histo</b>, <b>randomize</b>, <b>add_slash</b>.</dd> 
<dt><b>root</b></dt> 
<dd>Returns the file name of (the root of) the configuration file(s).</dd> 
<dt><b>site_url</b></dt> 
<dd>Returns a hashref &quot;{ site =&gt; url, ... }&quot;, as specified in the mirmon config file.</dd>
</dl> <h2>Mirmon::Mirror object methods</h2>
<p>A Mirmon::Mirror object represents the last known state of a mirror. It is normally created by <i>Mirmon::new()</i> from the state file, as specified in the mirmon config file. Mirmon::Mirror objects can be used to probe mirrors. <br/>
</p>
<p><b>attribute methods</b></p>
<dl> 
<dt><b>url</b></dt> 
<dd>The url as given in the mirror list.</dd> 
<dt><b>age</b></dt> 
<dd>The mirror's timestamp found by the last successful probe, or 'undef' if no probe was ever successful.</dd> 
<dt><b>last_status</b></dt> 
<dd>The status of the last probe, or 'undef' if the mirror was never probed.</dd> 
<dt><b>last_ok_probe</b></dt> 
<dd>The timestamp of the last successful probe or 'undef' if the mirror was never successfully probed.</dd> 
<dt><b>probe_history</b></dt> 
<dd>The probe history is a list of 's' (for success) and 'f' (for failure) characters indicating the result of the probe. New results are appended whenever the mirror is probed.</dd> 
<dt><b>state_history</b></dt> 
<dd>The state history consists of a timestamp, a '-' char, and a list of chars indicating a past status: 's' (fresh), 'b' (oldish), 'f' (old), 'z' (bad) or 'x' (skip). The timestamp indicates when the state history was last updated. The current status of the mirror is determined by the mirror's age and a few configuration parameters (min_sync, max_sync, max_poll). The state history is updated when the mirror is probed. If the last update of the history was less than 24 hours ago, the last status is replaced by the current status. If the last update of the history was more than 24 hours ago, the current status is appended to the history. One or more 'skip's are inserted, if the timestamp is two or more days old (when mirmon hasn't run for more than two days).</dd> 
<dt><b>last_probe</b></dt> 
<dd>The timestamp of the last probe, or 'undef' if the mirror was never probed.</dd>
</dl>
<p><b>object methods</b></p>
<dl> 
<dt><b>mirmon</b></dt> 
<dd>Returns the parent Mirmon object.</dd> 
<dt><b>state_history_time</b></dt> 
<dd>Returns the <i>time</i> part of the state_history attribute.</dd> 
<dt><b>state_history_hist</b></dt> 
<dd>Returns the <i>history</i> part of the state_history attribute.</dd> 
<dt><b>type</b>, <b>site</b>, <b>home</b></dt> 
<dd>For an url like <i>ftp://www.some.org/path/to/home</i>, the <b>type</b> is <i>ftp</i>, the <b>site</b> is <i>www.some.org</i>, and <b>home</b> is <i>ftp://www.some.org/</i>.</dd> 
<dt><b>age_in_days</b></dt> 
<dd>Returns the mirror's age (in fractional days), based on the mirror's timestamp as found by the last successful probe ; or based on the length of the state history if no probe was ever successful. Returns 'undef' if the mirror was never probed.</dd> 
<dt><b>mail</b></dt> 
<dd>Returns the mirror's contact address as specified in the mirror list.</dd> 
<dt><b>region</b></dt> 
<dd>Returns the mirror's country code as specified in the mirror list.</dd> 
<dt><b>start_probe</b></dt> 
<dd>Start a probe for the mirror in non-blocking mode ; returns the associated (IO::Handle) file handle. The caller must maintain an association between the handles and the mirror objects.</dd> 
<dt><b>finish_probe ( </b><b>$handle</b><b> )</b></dt> 
<dd>Sets the (IO::Handle) <b>$handle</b> to blocking IO ; reads a result from the handle, and updates the state of the mirror.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mirmon/">mirmon</a>(1)</p>
 <h2>AUTHOR</h2>
<pre>  (c) 2003-2016 Henk P. Penning
  Faculty of Science, Utrecht University
  http://www.staff.science.uu.nl/~penni101/ -- penning@uu.nl
  mirmon-2.11 - Sat Jul 23 09:12:31 2016 ; henkp
</pre>
