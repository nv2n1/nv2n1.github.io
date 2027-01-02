---
title: "Config::Properties(3)"
name: "config-properties"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-properties/"
description: "Config::Properties – Read and write property files"
---

<p>Config::Properties – Read and write property files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Properties;
  # reading...
  open my $fh, '&lt;', 'my_config.props'
    or die "unable to open configuration file";
  my $properties = Config::Properties-&gt;new();
  $properties-&gt;load($fh);
  $value = $properties-&gt;getProperty($key);
  # saving...
  open my $fh, '&gt;', 'my_config.props'
    or die "unable to open configuration file for writing";
  $properties-&gt;setProperty($key, $value);
  $properties-&gt;format('%s =&gt; %s');
  $properties-&gt;store($fh, $header );</code></pre><h2>DESCRIPTION</h2>
<p>Config::Properties is a near implementation of the java.util.Properties API. It is designed to allow easy reading, writing and manipulation of Java-style property files.</p>
<p>The format of a Java-style property file is that of a key-value pair separated by either whitespace, the colon (:) character, or the equals (=) character. Whitespace before the key and on either side of the separator is ignored.</p>
<p>Lines that begin with either a hash (#) or a bang (!) are considered comment lines and ignored.</p>
<p>A backslash (\) at the end of a line signifies a continuation and the next line is counted as part of the current line (minus the backslash, any whitespace after the backslash, the line break, and any whitespace at the beginning of the next line).</p>
<p>The official references used to determine this format can be found in the Java API docs for java.util.Properties at &lt;http://java.sun.com/j2se/1.5.0/docs/api/java/util/Properties.html&gt;.</p>
<p>When a property file is saved it is in the format &quot;key=value&quot; for each line. This can be changed by setting the format attribute using either $object-&gt;format( $format_string ) or $object-&gt;setFormat( $format_string ) (they do the same thing). The format string is fed to printf and must contain exactly two %s format characters. The first will be replaced with the key of the property and the second with the value. The string can contain no other printf control characters, but can be anything else. A newline will be automatically added to the end of the string. The current format string can be obtained by using $object-&gt;<b>format()</b> (with no arguments) or $object-&gt;<b>getFormat()</b>.</p>
<p>If a recent version of Text::Wrap is available, long lines are conveniently wrapped when saving.</p> <h2>METHODS</h2>
<p>&quot;Config::Property&quot; objects have this set of methods available:</p>
<dl> 
<dt>Config::Properties-&gt;new(%opts)</dt> 
<dd>Creates a new Config::Properties object. <p>The optional arguments are as follows:</p> </dd>
</dl> <dl> 
<dt>file =&gt; $filename</dt> 
<dd>Opens and reads the entries from the given properties file</dd> 
<dt>format =&gt; $format</dt> 
<dd>Sets the format using for saving the properties to a file. See &quot;setFormat&quot;.</dd> 
<dt>wrap =&gt; 0</dt> 
<dd>Disables wrapping of long lines when saving the properties to a file.</dd> 
<dt>defaults =&gt; $defaults</dt> 
<dd>Default configuration values. <p>The given parameter can be a hash reference or another Config::Properties object.</p> <p>In that way several configuration objects can be chained. For instance:</p>  <pre>  my %defaults = (...);
  my $global_config = Config::Properties-&gt;new(file =&gt; '/etc/foo.properties',
                                              defaults =&gt; \%defaults);
  my $user_config = Config::Properties-&gt;new(file =&gt; '/home/jsmith/.foo/foo.properties',
                                            defaults =&gt; $global_config);
    </pre> </dd> 
<dt>order =&gt; 'keep'|'alpha'|'none'</dt> 
<dd>Sets how to order the properties when saved to a file or when returned by &quot;properties&quot; and &quot;propertyNames&quot; methods. <p>&quot;alpha&quot; sorts the keys in alphanumeric order. &quot;keep&quot; keeps the order of the properties as added or read from a file. &quot;none&quot; returns the properties unordered.</p> </dd> 
<dt>encoding =&gt; $encoding</dt> 
<dd>IO encoding used to read the configuration file. See PerlIO. <p>When &quot;load&quot; is called the given encoding is used unless the file handler already has a encoding layer applied.</p> <p>&quot;latin1&quot; is used as the default encoding (as specified in the Java properties specification).</p> </dd> 
<dt>be_like_java =&gt; 1</dt> 
<dd>When this feature is enabled, the module will try to mimic the Java implementation as much as possible when saving files. <p>Currently, some escaping rules are changed and line wrapping is disabled.</p> </dd>
</dl> 
<dl> 
<dt>Config::Properties-&gt;new($defaults)</dt> 
<dd>Calling &quot;new&quot; in this way is deprecated.</dd> 
<dt>$p-&gt;getProperty($k, $default, $default2, ...)</dt> 
<dd>return property $k or when not defined, the first defined &quot;$default*&quot;.</dd> 
<dt>$p-&gt;requireProperty($k, $default, $default2, ...)</dt> 
<dd>this method is similar to &quot;getProperty&quot; but dies if the requested property is not found.</dd> 
<dt>$p-&gt;setProperty($k, $v)</dt> 
<dd>set property $k value to $v.</dd> 
<dt>$p-&gt;changeProperty($k, $v)</dt> 
 
<dt>$p-&gt;changeProperty($k, $v, $default, $default2, ...)</dt> 
<dd>method similar to &quot;setPropery&quot; but that does nothing when the new value is equal to the one returned by &quot;getProperty&quot;. <p>An example shows why it is useful:</p>  <pre>  my $defaults=Config::Properties-&gt;new();
  $defaults-&gt;setProperty(foo =&gt; 'bar');
  my $p1=Config::Properties-&gt;new($defaults);
  $p1-&gt;setProperty(foo =&gt; 'bar');   # we set here!
  $p1-&gt;store(FILE1); foo gets saved on the file
  my $p2=Config::Properties-&gt;new($defaults);
  $p2-&gt;changeProperty(foo =&gt; 'bar'); # does nothing!
  $p2-&gt;store(FILE2); # foo doesn't get saved on the file
    </pre> </dd> 
<dt>$p-&gt;deleteProperty($k)</dt> 
 
<dt>$p-&gt;deleteProperty($k, $recurse)</dt> 
<dd>deletes property $k from the object. <p>If $recurse is true, it also deletes any $k property from the default properties object.</p> </dd> 
<dt>$p-&gt;properties</dt> 
<dd>returns a flatten hash with all the property key/value pairs, i.e.:  <pre>  my %props=$p-&gt;properties;
    </pre> </dd> 
<dt>$p-&gt;getProperties</dt> 
<dd>returns a hash reference with all the properties (including those passed as defaults).</dd> 
<dt>$p-&gt;propertyNames;</dt> 
<dd>returns the names of all the properties (including those passed as defaults).</dd> 
<dt>$p-&gt;<b>splitToTree()</b></dt> 
 
<dt>$p-&gt;splitToTree($regexp)</dt> 
 
<dt>$p-&gt;splitToTree($regexp, $start)</dt> 
<dd>builds a tree from the properties, splitting the keys with the regular expression $re (or &quot;/\./&quot; by default). For instance:  <pre>  my $data = &lt;&lt;EOD;
  name = pete
  date.birth = 1958-09-12
  date.death = 2004-05-11
  surname = moo
  surname.length = 3
  EOD
  open my $fh, '&lt;', \$data;
  $cfg-&gt;load();
  my $tree = $cfg-&gt;splitToTree();
    </pre> <p>makes...</p>  <pre>  $tree = { date =&gt; { birth =&gt; '1958-09-12',
                      death =&gt; '2004-05-11' },
            name =&gt; 'pete',
            surname =&gt; { '' =&gt; 'moo',
                         length =&gt; '3' } };
    </pre> <p>The $start parameter allows one to split only a subset of the properties. For instance, with the same data as on the previous example:</p>  <pre>   my $subtree = $cfg-&gt;splitToTree(qr/\./, 'date');
    </pre> <p>makes...</p>  <pre>  $tree = { birth =&gt; '1958-09-12',
            death =&gt; '2004-05-11' };
    </pre> </dd> 
<dt>$p-&gt;setFromTree($tree)</dt> 
 
<dt>$p-&gt;setFromTree($tree, $separator)</dt> 
 
<dt>$p-&gt;setFromTree($tree, $separator, $start)</dt> 
<dd>This method sets properties from a tree of Perl hashes and arrays. It is the opposite of &quot;splitToTree&quot;. <p>$separator is the string used to join the parts of the property names. The default value is a dot (&quot;.&quot;).</p> <p>$start is a string used as the starting point for the property names.</p> <p>For instance:</p>  <pre>  my $c = Config::Properties-&gt;new;
  $c-&gt;setFromTree( { foo =&gt; { '' =&gt; one,
                              hollo =&gt; [2, 3, 4, 1] },
                     bar =&gt; 'doo' },
                   '-&gt;',
                   'mama')
  # sets properties:
  #      mama-&gt;bar = doo
  #      mama-&gt;foo = one
  #      mama-&gt;foo-&gt;hollo-&gt;0 = 2
  #      mama-&gt;foo-&gt;hollo-&gt;1 = 3
  #      mama-&gt;foo-&gt;hollo-&gt;2 = 4
  #      mama-&gt;foo-&gt;hollo-&gt;3 = 1
    </pre> </dd> 
<dt>$p-&gt;changeFromTree($tree)</dt> 
 
<dt>$p-&gt;changeFromTree($tree, $separator)</dt> 
 
<dt>$p-&gt;changeFromTree($tree, $separator, $start)</dt> 
<dd>similar to &quot;setFromTree&quot; but internally uses &quot;changeProperty&quot; instead of &quot;setProperty&quot; to set the property values.</dd> 
<dt>$p-&gt;load($file)</dt> 
<dd>loads properties from the open file $file. <p>Old properties on the object are discarded.</p> </dd> 
<dt>$p-&gt;save($file)</dt> 
 
<dt>$p-&gt;save($file, $header)</dt> 
 
<dt>$p-&gt;store($file)</dt> 
 
<dt>$p-&gt;store($file, $header)</dt> 
<dd>save the properties to the open file $file. Default properties are not saved.</dd> 
<dt>$p-&gt;saveToString($header)</dt> 
<dd>similar to &quot;save&quot;, but instead of saving to a file, it returns a string with the content.</dd> 
<dt>$p-&gt;<b>getFormat()</b></dt> 
 
<dt>$p-&gt;setFormat($f)</dt> 
<dd>get/set the format string used when saving the object to a file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Java docs for &quot;java.util.Properties&quot; at &lt;http://java.sun.com/j2se/1.3/docs/api/index.html&gt;.</p>
<p>Config::Properties::Simple for a simpler alternative interface to Config::Properties.</p> <h2>TODO</h2>
<p>Add support for derived format as supported by Java class org.apache.commons.configuration.PropertiesConfiguration (&lt;http://commons.apache.org/configuration/apidocs/org/apache/commons/configuration/PropertiesConfiguration.html&gt;)</p> <h2>AUTHORS</h2>
<p>&quot;Config::Properties&quot; was originally developed by Randy Jay Yarger. It was maintained for some time by Craig Manley and finally it passed hands to Salvador Fandiño &lt;sfandino@yahoo.com&gt;, the current maintainer.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001, 2002 by Randy Jay Yarger Copyright 2002, 2003 by Craig Manley. Copyright 2003-2009, 2011-2012, 2014-2015 by Salvador Fandiño.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
