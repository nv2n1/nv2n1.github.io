---
title: "Config::General::Extended(3)"
name: "config-general-extended"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-general-extended/"
description: "Config::General::Extended – Extended access to Config files"
---

<p>Config::General::Extended – Extended access to Config files</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::General;
 $conf = Config::General-&gt;new(
    -ConfigFile     =&gt; 'configfile',
    -ExtendedAccess =&gt; 1
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module which makes it possible to use object oriented methods to access parts of your config file.</p>
<p>Normally you don't call it directly.</p> <h2>METHODS</h2>
<dl> 
<dt>configfile('filename')</dt> 
<dd>Set the filename to be used by <b>save</b> to &quot;filename&quot;. It returns the current configured filename if called without arguments.</dd> 
<dt>obj('key')</dt> 
<dd>Returns a new object (of Config::General::Extended Class) from the given key. Short example: Assume you have the following config:  <pre> &lt;individual&gt;
      &lt;martin&gt;
         age   23
      &lt;/martin&gt;
      &lt;joseph&gt;
         age   56
      &lt;/joseph&gt;
 &lt;/individual&gt;
 &lt;other&gt;
      blah     blubber
      blah     gobble
      leer
 &lt;/other&gt;
    </pre> <p>and already read it in using <b>Config::General::Extended::new()</b>, then you can get a new object from the &quot;individual&quot; block this way:</p>  <pre> $individual = $conf-&gt;obj(&quot;individual&quot;);
    </pre> <p>Now if you call <b>getall</b> on <i>$individual</i><i></i> (just for reference) you would get:</p>  <pre> $VAR1 = (
    martin =&gt; { age =&gt; 13 }
         );
    </pre> <p>Or, here is another use:</p>  <pre> my $individual = $conf-&gt;obj(&quot;individual&quot;);
 foreach my $person ($conf-&gt;keys(&quot;individual&quot;)) {
    $man = $individual-&gt;obj($person);
    print &quot;$person is &quot; . $man-&gt;value(&quot;age&quot;) . &quot; years old\n&quot;;
 }
    </pre> <p>See the discussion on <b>hash()</b> and <b>value()</b> below.</p> <p>If the key from which you want to create a new object is empty, an empty object will be returned. If you run the following on the above config:</p>  <pre> $obj = $conf-&gt;obj(&quot;other&quot;)-&gt;obj(&quot;leer&quot;);
    </pre> <p>Then $obj will be empty, just like if you have had run this:</p>  <pre> $obj = Config::General::Extended-&gt;new( () );
    </pre> <p>Read operations on this empty object will return nothing or even fail. But you can use an empty object for <i>creating</i> a new config using write operations, i.e.:</p>  <pre> $obj-&gt;someoption(&quot;value&quot;);
    </pre> <p>See the discussion on <b>AUTOLOAD METHODS</b> below.</p> <p>If the key points to a list of hashes, a list of objects will be returned. Given the following example config:</p>  <pre> &lt;option&gt;
   name = max
 &lt;/option&gt;
 &lt;option&gt;
   name = bea
 &lt;/option&gt;
    </pre> <p>you could write code like this to access the list the OOP way:</p>  <pre> my $objlist = $conf-&gt;obj(&quot;option&quot;);
 foreach my $option (@{$objlist}) {
  print $option-&gt;name;
 }
    </pre> <p>Please note that the list will be returned as a reference to an array.</p> <p>Empty elements or non-hash elements of the list, if any, will be skipped.</p> </dd> 
<dt>hash('key')</dt> 
<dd>This method returns a hash(if it <b>is</b> one!) from the config which is referenced by &quot;key&quot;. Given the sample config above you would get:  <pre> my %sub_hash = $conf-&gt;hash(&quot;individual&quot;);
 print Dumper(\%sub_hash);
 $VAR1 = {
    martin =&gt; { age =&gt; 13 }
         };
    </pre> </dd> 
<dt>array('key')</dt> 
<dd>This the equivalent of <b>hash()</b> mentioned above, except that it returns an array. Again, we use the sample config mentioned above:  <pre> $other = $conf-&gt;obj(&quot;other&quot;);
 my @blahs = $other-&gt;array(&quot;blah&quot;);
 print Dumper(\@blahs);
 $VAR1 = [ &quot;blubber&quot;, &quot;gobble&quot; ];
    </pre> </dd> 
<dt>value('key')</dt> 
<dd>This method returns the scalar value of a given key. Given the following sample config:  <pre> name  = arthur
 age   = 23
    </pre> <p>you could do something like that:</p>  <pre> print $conf-&gt;value(&quot;name&quot;) . &quot; is &quot; . $conf-&gt;value(&quot;age&quot;) . &quot; years old\n&quot;;
    </pre> <p>You can use this method also to set the value of &quot;key&quot; to something if you give over a hash reference, array reference or a scalar in addition to the key. An example:</p>  <pre> $conf-&gt;value(&quot;key&quot;, \%somehash);
 # or
 $conf-&gt;value(&quot;key&quot;, \@somearray);
 # or
 $conf-&gt;value(&quot;key&quot;, $somescalar);
    </pre> <p>Please note, that this method does not complain about existing values within &quot;key&quot;!</p> </dd> 
<dt>is_hash('key') is_array('key') is_scalar('key')</dt> 
<dd>As seen above, you can access parts of your current config using hash, array or scalar methods. But you are right if you guess, that this might become problematic, if for example you call <b>hash()</b> on a key which is in real not a hash but a scalar. Under normal circumstances perl would refuse this and die. <p>To avoid such behavior you can use one of the methods <b>is_hash()</b> <b>is_array()</b> <b>is_scalar()</b> to check if the value of &quot;key&quot; is really what you expect it to be.</p> <p>An example(based on the config example from above):</p>  <pre> if($conf-&gt;is_hash(&quot;individual&quot;) {
    $individual = $conf-&gt;obj(&quot;individual&quot;);
 }
 else {
    die &quot;You need to configure a &quot;individual&quot; block!\n&quot;;
 }
    </pre> </dd> 
<dt>exists('key')</dt> 
<dd>This method returns just true if the given key exists in the config.</dd> 
<dt>keys('key')</dt> 
<dd>Returns an array of the keys under the specified &quot;key&quot;. If you use the example config above you could do that:  <pre> print Dumper($conf-&gt;keys(&quot;individual&quot;);
 $VAR1 = [ &quot;martin&quot;, &quot;joseph&quot; ];
    </pre> <p>If no key name was supplied, then the keys of the object itself will be returned.</p> <p>You can use this method in <b>foreach</b> loops as seen in an example above(<b>obj()</b> ).</p> </dd> 
<dt>delete('key')</dt> 
<dd>This method removes the given key and all associated data from the internal hash structure. If 'key' contained data, then this data will be returned, otherwise undef will be returned.</dd> 
<dt>find(@list)</dt> 
<dd>Given a list of nodes, -&gt;find will search for a tree that branches in just this way, returning the Config::General::Extended object it finds at the bottom if it exists. You can also search partway down the tree and -&gt;find should return where you left off. <p>For example, given the values <b>find (qw (A B C))</b> and the following tree (&lt;/end&gt; tags omitted for brevity):</p>  <pre> &lt;A&gt;
        &lt;FOO&gt;
                ...
        &lt;B&gt;
                &lt;BAZ&gt;
                        ...
                &lt;C&gt;
                        BAR = shoo
    </pre> <p><b>find()</b> will find the object at <i>C</i> with the value BAR = shoo and return it.</p> </dd>
</dl> <h2>AUTOLOAD METHODS</h2>
<p>Another useful feature is implemented in this class using the <b>AUTOLOAD</b> feature of perl. If you know the keynames of a block within your config, you can access to the values of each individual key using the method notation. See the following example and you will get it:</p>
<p>We assume the following config:</p>

<pre> &lt;person&gt;
    name    = Moser
    prename = Peter
    birth   = 12.10.1972
 &lt;/person&gt;
</pre>
<p>Now we read it in and process it:</p>

<pre> my $conf = Config::General::Extended-&gt;new(&quot;configfile&quot;);
 my $person = $conf-&gt;obj(&quot;person&quot;);
 print $person-&gt;prename . &quot; &quot; . $person-&gt;name . &quot; is &quot; . $person-&gt;age . &quot; years old\n&quot;;
</pre>
<p>This notation supports only scalar values! You need to make sure, that the block &lt;person&gt; does not contain any subblock or multiple identical options(which will become an array after parsing)!</p>
<p>If you access a non-existent key this way, Config::General will croak an error. You can turn this behavior off by setting <b>-StrictObjects</b> to 0 or &quot;no&quot;. In this case undef will be returned.</p>
<p>Of course you can use this kind of methods for writing data too:</p>

<pre> $person-&gt;name(&quot;Neustein&quot;);
</pre>
<p>This changes the value of the &quot;name&quot; key to &quot;Neustein&quot;. This feature behaves exactly like <b>value()</b>, which means you can assign hash or array references as well and that existing values under the given key will be overwritten.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2022 Thomas Linden</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p> <h2>BUGS</h2>
<p>none known yet.</p> <h2>AUTHOR</h2>
<p>Thomas Linden &lt;tlinden |AT| cpan.org&gt;</p> <h2>VERSION</h2>
<p>2.07</p>
