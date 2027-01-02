---
title: "Config::Pit(3)"
name: "config-pit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-pit/"
description: "Config::Pit – Manage settings"
---

<p>Config::Pit – Manage settings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Pit;
  my $config = pit_get("example.com", require =&gt; {
    "username" =&gt; "your username on example",
    "password" =&gt; "your password on example"
  });
  # if the fields are not set, open setting by $EDITOR
  # with YAML-dumped default values (specified at C&lt;require&gt;).
  # use $config-&gt;{username}, $config-&gt;{password}</code></pre><h2>DESCRIPTION</h2>
<p>Config::Pit is account setting management library. This library automates editing settings used in scripts.</p>
<p>Original library is written in Ruby and published as pit gem with management command.</p>
<p>You can install it by rubygems:</p>

<pre>  $ sudo gem install pit
  $ pit set example.com
  # open setting of example.com with $EDITOR.
</pre>
<p>And Config::Pit provides ppit command which is pit command written in Perl.</p>
<p>See:</p>

<pre>  $ ppit help
</pre> <h2>FUNCTIONS</h2> <h3>Config::Pit::get(setting_name, opts)</h3>
<p>Get setting named &quot;setting_name&quot; from current profile.</p>

<pre>  my $config = Config::Pit::get(&quot;example.com&quot;);
</pre>
<p>This is same as below:</p>

<pre>  my $config = pit_get(&quot;example.com&quot;);
</pre>
<p>opts:</p>
<dl> 
<dt><b>require</b></dt> 
<dd>Specify fields you want as key and hint (description or default value) of the field as value.  <pre>  my $config = pit_get(&quot;example.com&quot;, require =&gt; {
    &quot;username&quot; =&gt; &quot;your username on example.com&quot;,
    &quot;password&quot; =&gt; &quot;your password on example.com&quot;
  });
    </pre> <p>&quot;require&quot; specified, module check the required fields all exist in setting. If not exist, open the setting by $EDITOR with merged setting with current setting.</p> </dd>
</dl> <h3>Config::Pit::set(setting_name, opts)</h3>
<p>Set setting named &quot;setting_name&quot; to current profile.</p>

<pre>  Config::Pit::set(&quot;example.com&quot;); #=&gt; will open setting with $EDITOR
</pre>
<p>opts:</p>
<dl> 
<dt><b>data</b></dt> 
<dd> <pre>  Config::Pit::set(&quot;example.com&quot;, data =&gt; {
    username =&gt; &quot;foobar&quot;,
    password =&gt; &quot;barbaz&quot;,
  });
    </pre> <p>When &quot;data&quot; specified, will not open $EDITOR and set the data directly.</p> </dd> 
<dt><b>config</b></dt> 
<dd> <pre>  Config::Pit::set(&quot;example.com&quot;, config =&gt; {
    username =&gt; &quot;config description or default value&quot;,
    password =&gt; &quot;same as above&quot;,
  });
    </pre> <p>Open $EDITOR with merged setting with specified config.</p> </dd>
</dl> <h3>Config::Pit::switch(profile_name);</h3>
<p>Switch profile to &quot;profile_name&quot;.</p>
<p>Profile is setting set:</p>

<pre>  $ pit get foobar
  # foo bar...
  $ pit switch devel
  Switch profile to devel
  $ pit get foobar
  # bar baz
  $ pit switch
  Switch profile to default
  $ pit get foobar
  # foo bar...
</pre> <h2>AUTHOR</h2>
<p>cho45 &lt;cho45@lowreal.net&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lowreal.rubyforge.org/pit/&gt; is pit in Ruby.</p>
<p><i>bin/ppit</i> is pit command in Perl.</p>
