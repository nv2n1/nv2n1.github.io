---
title: "Catmandu::Fix(3)"
name: "catmandu-fix"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix/"
description: "Catmandu::Fix – a Catmandu class used for data transformations"
---

<p>Catmandu::Fix – a Catmandu class used for data transformations</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert JSON --fix 'add(foo,bar)' &lt; data.json
    $ catmandu convert YAML --fix 'upcase(job) remove(test)' &lt; data.yml
    $ catmandu convert CSV  --fix 'sort(tags)' &lt; data.csv
    $ catmandu run /tmp/myfixes.txt
    $ catmandu convert OAI --url http://biblio.ugent.be/oai --fix /tmp/myfixes.txt
    # With preprocessing
    $ catmandu convert JSON --var field=foo --fix 'add({{field}},bar)' &lt; data.json
    # From Perl
    use Catmandu;
    my $fixer = Catmandu-&gt;fixer('upcase(job)','removed(test)');
    my $fixer = Catmandu-&gt;fixer('/tmp/myfixes.txt');
    # Convert data
    my $arr      = $fixer-&gt;fix([ ... ]);
    my $hash     = $fixer-&gt;fix({ ... });
    my $importer = Catmandu-&gt;importer('YAML', file =&gt; 'data.yml');
    my $fixed_importer = $fixer-&gt;fix($importer);
    # With preprocessing
    my $fixer = Catmandu::Fix-&gt;new(
        variables =&gt; {x =&gt; 'foo', y =&gt; 'bar'},
        fixes =&gt; ['add({{x}},{{y}})'],
    );
    # Inline fixes
    use Catmandu::Fix::upcase as =&gt; 'my_upcase';
    use Catmandu::Fix::remove as =&gt; 'my_remove';
    my $hash = { 'job' =&gt; 'librarian' , deep =&gt; { nested =&gt; '1'} };
    my_upcase($hash,'job');
    my_remove($hash,'deep.nested');</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Fix is a Perl package that can transform data. These packages are used for easy data manipulation by non programmers. The main intention is to use fixes on the command line or in Fix scripts. A small DSL language is available to execute many Fix command on a stream of data.</p>
<p>When a &quot;fix&quot; argument is given to a Catmandu::Importer, Catmandu::Exporter or Catmandu::Store then the transformations are executed on every item in the stream.</p> <h2>FIX LANGUAGE</h2>
<p>A Fix script is a collection of one or more Fix commands. The fixes are executed on every record in the dataset. If this command is executed on the command line:</p>

<pre>    $ catmandu convert JSON --fix 'upcase(title); add(deep.nested.field,1)' &lt; data.json
</pre>
<p>then all the title fields will be upcased and a new deeply nested field will be added:</p>

<pre>    { &quot;title&quot;:&quot;foo&quot; }
    { &quot;title&quot;:&quot;bar&quot; }
</pre>
<p>becomes:</p>

<pre>    { &quot;title&quot;:&quot;FOO&quot; , &quot;deep&quot;:{&quot;nested&quot;:{&quot;field&quot;:1}} }
    { &quot;title&quot;:&quot;BAR&quot; , &quot;deep&quot;:{&quot;nested&quot;:{&quot;field&quot;:1}} }
</pre>
<p>Using the command line, Fix commands need a semicolon (;) as separator. All these commands can also be written into a Fix script where semicolons are not required:</p>

<pre>    $ catmandu convert JSON --fix script.fix &lt; data.json
</pre>
<p>where &quot;script.fix&quot; contains:</p>

<pre>    upcase(title)
    add(deep.nested.field,1)
</pre>
<p>Conditionals can be used to provide the logic when to execute fixes:</p>

<pre>    if exists(error)
        set(valid, 0)
    end
    if exists(error)
        set(is_valid, 0)
    elsif exists(warning)
        set(is_valid, 1)
        log(...)
    else
        set(is_valid, 1)
    end
    unless all_match(title, &quot;PERL&quot;)
        add(is_perl, &quot;noooo&quot;)
    end
    exists(error) and set(is_valid, 0)
    exists(error) &amp;&amp; set(is_valid, 0)
    exists(title) or log('title missing')
    exists(title) || log('title missing')
</pre>
<p>Binds are used to manipulate the context in which Fixes are executed. E.g. execute a fix on every item in a list:</p>

<pre>     # 'demo' is an array of hashes
     bind list(path:demo)
        add_field(foo,bar)
     end
     # do is an alias for bind
     do list(path:demo)
        add_field(foo,bar)
     end
</pre>
<p>To delete records from a stream of data the &quot;reject&quot; Fix can be used:</p>

<pre>    reject()           #  Reject all in the stream
    if exists(foo)
        reject()       # Reject records that contain a 'foo' field
    end
    reject exists(foo) # Reject records that contain a 'foo' field
</pre>
<p>The opposite of &quot;reject&quot; is &quot;select&quot;:</p>

<pre>    select()           # Keep all records in the stream
    select exists(foo) # Keep only the records that contain a 'foo' field
</pre>
<p>Comments in Fix scripts are all lines (or parts of a line) that start with a hash (#):</p>

<pre>    # This is ignored
    add(test,123)      # This is also a comment
</pre>
<p>You can load fixes from another namespace with the &quot;use&quot; statement:</p>

<pre>    # this will look for fixes in the Foo::Bar namespace and make them
    # available prefixed by fb
    use(foo.bar, as: fb)
    fb.baz()
    # this will look for Foo::Bar::Condition::is_baz
    if fb.is_baz()
       ...
       fix()
       ...
    end
</pre> <h2>FIX COMMANDS, ARGUMENTS AND OPTIONS</h2>
<p>Fix commands manipulate data or in some cases execute side effects. Fix commands have zero or more arguments and zero or more options. Fix command arguments are separated by commas &quot;,&quot;. Fix options are name/value pairs separated by a colon &quot;:&quot;.</p>

<pre>    # A command with zero arguments
    my_command()
    # A command with multiple arguments
    my_other_command(foo,bar,test)
    # A command with optional arguments
    my_special_command(foo,bar,color:blue,size:12)
</pre>
<p>All command arguments are treated as strings. These strings can be FIX PATHs pointing to values or string literals. When command line arguments don't contain special characters comma &quot;,&quot; , equal &quot;=&quot; , great than &quot;&gt;&quot; or colon &quot;:&quot;, then they can be written as-is. Otherwise, the arguments need to be quoted with single or double quotes:</p>

<pre>    # Both commands below have the same effect
    my_other_command(foo,bar,test)
    my_other_command(&quot;foo&quot;,&quot;bar&quot;,&quot;test&quot;)
    # Illegal syntax
    my_special_command(foo,http://test.org,color:blue,size:12) # &lt;- syntax error
    # Correct syntax
    my_special_command(foo,&quot;http://test.org&quot;,color:blue,size:12)
    
    # Or, alternative
    my_special_command(&quot;foo&quot;,&quot;http://test.org&quot;,color:&quot;blue&quot;,size:12)
</pre> <h2>FIX PATHS</h2>
<p>Most of the Fix commands use paths to point to values in a data record. E.g. 'foo.2.bar' is a key 'bar' which is the 3-rd value of the key 'foo'. E.g. &quot;foo.''&quot; is a an empty string key which is the value of the key 'foo'.</p>
<p>A special case is when you want to point to all items in an array. In this case the wildcard '*' can be used. E.g. 'foo.*' points to all the items in the 'foo' array.</p>
<p>For array values there are special wildcards available:</p>

<pre> * $append   - Add a new item at the end of an array
 * $prepend  - Add a new item at the start of an array
 * $first    - Syntactic sugar for index '0' (the head of the array)
 * $last     - Syntactic sugar for index '-1' (the tail of the array)
</pre>
<p>E.g.</p>

<pre> # Create { mods =&gt; { titleInfo =&gt; [ { 'title' =&gt; 'a title' }] } };
 add('mods.titleInfo.$append.title', 'a title');
 # Create { mods =&gt; { titleInfo =&gt; [ { 'title' =&gt; 'a title' } , { 'title' =&gt; 'another title' }] } };
 add('mods.titleInfo.$append.title', 'another title');
 # Create { mods =&gt; { titleInfo =&gt; [ { 'title' =&gt; 'foo' } , { 'title' =&gt; 'another title' }] } };
 add('mods.titleInfo.$first.title', 'foo');
 # Create { mods =&gt; { titleInfo =&gt; [ { 'title' =&gt; 'foo' } , { 'title' =&gt; 'bar' }] } };
 add('mods.titleInfo.$last.title', 'bar');
</pre>
<p>Some Fix commands can implement an alternatice path syntax to point to values. See for example Catmandu::MARC, &lt;Catmandu:PICA&gt;:</p>

<pre> # Copy the MARC 245a field to the my.title field
 marc_map(245a,my.title)
</pre> <h2>OPTIONS</h2> <h3>fixes</h3>
<p>An array of fixes. Catmandu::Fix which will execute every fix in consecutive order. A fix can be the name of a Catmandu::Fix::* routine, or the path to a plain text file containing all the fixes to be executed. Required.</p> <h3>preprocess</h3>
<p>If set to 1, fix files or inline fixes will first be preprocessed as a moustache template. See &quot;variables&quot; below for an example. Default is 0, no preprocessing.</p> <h3>variables</h3>
<p>An optional hashref of variables that are used to preprocess the fix files or inline fixes as a moustache template. Setting the &quot;variables&quot; option also sets &quot;preprocess&quot; to 1.</p>

<pre>    my $fixer = Catmandu::Fix-&gt;new(
        variables =&gt; {x =&gt; 'foo', y =&gt; 'bar'},
        fixes =&gt; ['add({{x}},{{y}})'],
    );
    my $data = {};
    $fixer-&gt;fix($data);
    # $data is now {foo =&gt; 'bar'}
</pre> <h2>METHODS</h2> <h3>fix(HASH)</h3>
<p>Execute all the fixes on a HASH. Returns the fixed HASH.</p> <h3>fix(ARRAY)</h3>
<p>Execute all the fixes on every element in the ARRAY. Returns an ARRAY of fixes.</p> <h3>fix(Catmandu::Iterator)</h3>
<p>Execute all the fixes on every item in an Catmandu::Iterator. Returns a (lazy) iterator on all the fixes.</p> <h3>fix(sub {})</h3>
<p>Executes all the fixes on a generator function. Returns a new generator with fixed data.</p> <h3>log</h3>
<p>Return the current logger. See Catmandu for activating the logger in your main code.</p> <h2>CODING</h2>
<p>One can extend the Fix language by creating own custom-made fixes. Three methods are available to create an new fix function:</p>

<pre>  * Simplest: create a class that implements a C&lt;fix&gt; method.
  * For most use cases: create a class that consumes the C&lt;Catmandu::Fix::Builder&gt; role and use C&lt;Catmandu::Path&gt; to build your fixer.
  * Hardest: create a class that emits Perl code that will be evaled by the Fix module.
</pre>
<p>Both methods will be explained shortly.</p> <h3>Quick and easy</h3>
<p>A Fix function is a Perl class in the &quot;Catmandu::Fix&quot; namespace that implements a &quot;fix&quot; method. The &quot;fix&quot; methods accepts a Perl hash as input and returns a (fixed) Perl hash as output. As an example, the code belows implements the &quot;meow&quot; Fix which inserts a 'meow' field with value 'purrrrr'.</p>

<pre>    package Catmandu::Fix::meow;
    use Moo;
    sub fix {
        my ($self,$data) = @_;
        $data-&gt;{meow} = 'purrrrr';
        $data;
    }
    1;
</pre>
<p>Given this Perl class, the following fix statement can be used in your application:</p>

<pre>    # Will add 'meow' = 'purrrrr' to the data
    meow()
</pre>
<p>Use the quick and easy method when your fixes are not dependent on reading or writing data from/to a JSON path. Your Perl classes need to implement their own logic to read or write data into the given Perl hash.</p>
<p>Fix arguments are passed as arguments to the &quot;new&quot; function of the Perl class. As in</p>

<pre>    # In the fix file...
    meow('test123', count: 4)
    # ...will be translated into this pseudo code
    my $fix = Catmandu::Fix::meow-&gt;new('test123', count: 4);
</pre>
<p>Using Moo these arguments can be catched with Catmandu::Fix::Has package:</p>

<pre>    package Catmandu::Fix::meow;
    use Catmandu::Sane;
    use Moo;
    use Catmandu::Fix::Has;
    has msg   =&gt; (fix_arg =&gt; 1); # required parameter 1
    has count =&gt; (fix_opt =&gt; 1, default =&gt; sub { 4 }); # optional parameter 'count' with default value 4
    sub fix {
        my ($self,$data) = @_;
        $data-&gt;{meow} = $self-&gt;msg x $self-&gt;count;
        $data;
    }
    1;
</pre>
<p>Using this code the fix statement can be used like:</p>

<pre>    # Will add 'meow' = 'purrpurrpurrpurr'
    meow('purr', count: 4)
</pre>
<p>To allow using the fix as inline function in Perl code use Catmandu::Fix::Inlineable:</p>

<pre>    with 'Catmandu::Fix::Inlineable';
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fixable, Catmandu::Importer, Catmandu::Exporter, Catmandu::Store, Catmandu::Bag</p>
