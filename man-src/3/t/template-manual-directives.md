---
title: "Template::Manual::Directives(3)"
name: "template-manual-directives"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-directives/"
description: "Template::Manual::Directives – Template directives"
---

<p>Template::Manual::Directives – Template directives</p> <h2>Accessing and Updating Template Variables</h2> <h3>GET</h3>
<p>The &quot;GET&quot; directive retrieves and outputs the value of the named variable.</p>

<pre>    [% GET foo %]
</pre>
<p>The &quot;GET&quot; keyword is optional. A variable can be specified in a directive tag by itself.</p>

<pre>    [% foo %]
</pre>
<p>The variable can have an unlimited number of elements, each separated by a dot. Each element can have arguments specified within parentheses.</p>

<pre>    [% foo %]
    [% bar.baz %]
    [% biz.baz(10) %]
    ...etc...
</pre>
<p>See Template::Manual::Variables for a full discussion on template variables.</p>
<p>You can also specify expressions using the logical (&quot;and&quot;, &quot;or&quot;, &quot;not&quot;, &quot;?&quot;, &quot;:&quot;) and mathematic operators (&quot;+&quot;, &quot;-&quot;, &quot;*&quot;, &quot;/&quot;, &quot;%&quot;, &quot;mod&quot;, &quot;div&quot;).</p>

<pre>    [% template.title or default.title %]
    [% score * 100 %]
    [% order.nitems ? checkout(order.total) : 'no items' %]
</pre>
<p>The &quot;div&quot; operator returns the integer result of division. Both &quot;%&quot; and &quot;mod&quot; return the modulus (i.e. remainder) of division.</p>

<pre>    [% 15 / 6 %]            # 2.5
    [% 15 div 6 %]          # 2
    [% 15 mod 6 %]          # 3
</pre> <h3>CALL</h3>
<p>The &quot;CALL&quot; directive is similar to &quot;GET&quot; in evaluating the variable named, but doesn't print the result returned. This can be useful when a variable is bound to a sub-routine or object method which you want to call but aren't interested in the value returned.</p>

<pre>    [% CALL dbi.disconnect %]
    [% CALL inc_page_counter(page_count) %]
</pre> <h3>SET</h3>
<p>The &quot;SET&quot; directive allows you to assign new values to existing variables or create new temporary variables.</p>

<pre>    [% SET title = 'Hello World' %]
</pre>
<p>The &quot;SET&quot; keyword is also optional.</p>

<pre>    [% title = 'Hello World' %]
</pre>
<p>Variables may be assigned the values of other variables, unquoted numbers (2.718), literal text ('single quotes') or quoted text (&quot;double quotes&quot;). In the latter case, any variable references within the text will be interpolated when the string is evaluated. Variables should be prefixed by &quot;$&quot;, using curly braces to explicitly scope the variable name where necessary.</p>

<pre>    [% foo  = 'Foo'  %]               # literal value 'Foo'
    [% bar  =  foo   %]               # value of variable 'foo'
    [% cost = '$100' %]               # literal value '$100'
    [% item = &quot;$bar: ${cost}.00&quot; %]   # value &quot;Foo: $100.00&quot;
</pre>
<p>Multiple variables may be assigned in the same directive and are evaluated in the order specified. Thus, the above could have been written:</p>

<pre>    [% foo  = 'Foo'
       bar  = foo
       cost = '$100'
       item = &quot;$bar: ${cost}.00&quot;
    %]
</pre>
<p>Simple expressions can also be used, as per &quot;GET&quot;.</p>

<pre>    [% ten    = 10
       twenty = 20
       thirty = twenty + ten
       forty  = 2 * twenty
       fifty  = 100 div 2
       six    = twenty mod 7
    %]
</pre>
<p>You can concatenate strings together using the '_' underscore operator. In Perl 5, the &quot;.&quot; dot is used for string concatenation, but in Perl 6, as in the Template Toolkit, the &quot;.&quot; dot will be used as the method calling operator and '_' underscore will be used for string concatenation. Note that the operator must be specified with surrounding whitespace which, as Larry says, is construed as a feature:</p>

<pre>    [% copyright = '(C) Copyright' _ year _ ' ' _ author %]
</pre>
<p>You can, of course, achieve a similar effect with double quoted string interpolation.</p>

<pre>    [% copyright = &quot;(C) Copyright $year $author&quot; %]
</pre> <h3>DEFAULT</h3>
<p>The &quot;DEFAULT&quot; directive is similar to &quot;SET&quot; but only updates variables that are currently undefined or have no &quot;true&quot; value (in the Perl sense).</p>

<pre>    [% DEFAULT
        name = 'John Doe'
        id   = 'jdoe'
    %]
</pre>
<p>This can be particularly useful in common template components to ensure that some sensible default are provided for otherwise undefined variables.</p>

<pre>    [% DEFAULT
       title = 'Hello World'
       bgcol = '#ffffff'
    %]
    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body bgcolor=&quot;[% bgcol %]&quot;&gt;
        ...etc...
</pre> <h2>Processing Template Files and Blocks</h2> <h3>INSERT</h3>
<p>The &quot;INSERT&quot; directive is used to insert the contents of an external file at the current position.</p>

<pre>    [% INSERT myfile %]
</pre>
<p>No attempt to parse or process the file is made. The contents, possibly including any embedded template directives, are inserted intact.</p>
<p>The filename specified should be relative to one of the &quot;INCLUDE_PATH&quot; directories. Absolute (i.e. starting with &quot;/&quot;) and relative (i.e. starting with &quot;.&quot;) filenames may be used if the &quot;ABSOLUTE&quot; and &quot;RELATIVE&quot; options are set, respectively. Both these options are disabled by default.</p>

<pre>    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; '/here:/there',
    });
    $template-&gt;process('myfile');
</pre>
<p><i>myfile</i>:</p>

<pre>    [% INSERT foo %]            # looks for /here/foo then /there/foo
    [% INSERT /etc/passwd %]    # file error: ABSOLUTE not set
    [% INSERT ../secret %]      # file error: RELATIVE not set
</pre>
<p>For convenience, the filename does not need to be quoted as long as it contains only alphanumeric characters, underscores, dots or forward slashes. Names containing any other characters should be quoted.</p>

<pre>    [% INSERT misc/legalese.txt            %]
    [% INSERT 'dos98/Program Files/stupid' %]
</pre>
<p>To evaluate a variable to specify a filename, you should explicitly prefix it with a &quot;$&quot; or use double-quoted string interpolation.</p>

<pre>    [% language = 'en'
       legalese = 'misc/legalese.txt'
    %]
    [% INSERT $legalese %]              # misc/legalese.txt
    [% INSERT &quot;$language/$legalese&quot; %]  # en/misc/legalese.txt
</pre>
<p>Multiple files can be specified using &quot;+&quot; as a delimiter. All files should be unquoted names or quoted strings. Any variables should be interpolated into double-quoted strings.</p>

<pre>    [% INSERT legalese.txt + warning.txt %]
    [% INSERT  &quot;$legalese&quot; + warning.txt %]  # requires quoting
</pre> <h3>INCLUDE</h3>
<p>The &quot;INCLUDE&quot; directive is used to process and include the output of another template file or block.</p>

<pre>    [% INCLUDE header %]
</pre>
<p>If a &quot;BLOCK&quot; of the specified name is defined in the same file, or in a file from which the current template has been called (i.e. a parent template) then it will be used in preference to any file of the same name.</p>

<pre>    [% INCLUDE table %]     # uses BLOCK defined below
    [% BLOCK table %]
       &lt;table&gt;
         ...
       &lt;/table&gt;
    [% END %]
</pre>
<p>If a &quot;BLOCK&quot; definition is not currently visible then the template name should be a file relative to one of the &quot;INCLUDE_PATH&quot; directories, or an absolute or relative file name if the &quot;ABSOLUTE&quot;/&quot;RELATIVE&quot; options are appropriately enabled. The &quot;INCLUDE&quot; directive automatically quotes the filename specified, as per &quot;INSERT&quot; described above. When a variable contains the name of the template for the &quot;INCLUDE&quot; directive, it should be explicitly prefixed by &quot;$&quot; or double-quoted</p>

<pre>    [% myheader = 'my/misc/header' %]
    [% INCLUDE   myheader  %]           # 'myheader'
    [% INCLUDE  $myheader  %]           # 'my/misc/header'
    [% INCLUDE &quot;$myheader&quot; %]           # 'my/misc/header'
</pre>
<p>Any template directives embedded within the file will be processed accordingly. All variables currently defined will be visible and accessible from within the included template.</p>

<pre>    [% title = 'Hello World' %]
    [% INCLUDE header %]
    &lt;body&gt;
    ...
</pre>
<p><i>header</i>:</p>

<pre>    &lt;html&gt;
    &lt;title&gt;[% title %]&lt;/title&gt;
</pre>
<p>output:</p>

<pre>    &lt;html&gt;
    &lt;title&gt;Hello World&lt;/title&gt;
    &lt;body&gt;
    ...
</pre>
<p>Local variable definitions may be specified after the template name, temporarily masking any existing variables. Insignificant whitespace is ignored within directives so you can add variable definitions on the same line, the next line or split across several line with comments interspersed, if you prefer.</p>

<pre>    [% INCLUDE table %]
    [% INCLUDE table title=&quot;Active Projects&quot; %]
    [% INCLUDE table
         title   = &quot;Active Projects&quot;
         bgcolor = &quot;#80ff00&quot;    # chartreuse
         border  = 2
    %]
</pre>
<p>The &quot;INCLUDE&quot; directive localises (i.e. copies) all variables before processing the template. Any changes made within the included template will not affect variables in the including template.</p>

<pre>    [% foo = 10 %]
    foo is originally [% foo %]
    [% INCLUDE bar %]
    foo is still [% foo %]
    [% BLOCK bar %]
       foo was [% foo %]
       [% foo = 20 %]
       foo is now [% foo %]
    [% END %]
</pre>
<p>output:</p>

<pre>    foo is originally 10
       foo was 10
       foo is now 20
    foo is still 10
</pre>
<p>Technical Note: the localisation of the stash (that is, the process by which variables are copied before an &quot;INCLUDE&quot; to prevent being overwritten) is only skin deep. The top-level variable namespace (hash) is copied, but no attempt is made to perform a deep-copy of other structures (hashes, arrays, objects, etc.) Therefore, a &quot;foo&quot; variable referencing a hash will be copied to create a new &quot;foo&quot; variable but which points to the same hash array. Thus, if you update compound variables (e.g. &quot;foo.bar&quot;) then you will change the original copy, regardless of any stash localisation. If you're not worried about preserving variable values, or you trust the templates you're including then you might prefer to use the &quot;PROCESS&quot; directive which is faster by virtue of not performing any localisation.</p>
<p>You can specify dotted variables as &quot;local&quot; variables to an &quot;INCLUDE&quot; directive. However, be aware that because of the localisation issues explained above (if you skipped the previous Technical Note above then you might want to go back and read it or skip this section too), the variables might not actually be &quot;local&quot;. If the first element of the variable name already references a hash array then the variable update will affect the original variable.</p>

<pre>    [% foo = {
           bar = 'Baz'
       }
    %]
    [% INCLUDE somefile foo.bar='Boz' %]
    [% foo.bar %]           # Boz
</pre>
<p>This behaviour can be a little unpredictable (and may well be improved upon in a future version). If you know what you're doing with it and you're sure that the variables in question are defined (nor not) as you expect them to be, then you can rely on this feature to implement some powerful &quot;global&quot; data sharing techniques. Otherwise, you might prefer to steer well clear and always pass simple (undotted) variables as parameters to &quot;INCLUDE&quot; and other similar directives.</p>
<p>If you want to process several templates in one go then you can specify each of their names (quoted or unquoted names only, no unquoted $variables) joined together by &quot;+&quot;. The &quot;INCLUDE&quot; directive will then process them in order.</p>

<pre>    [% INCLUDE html/header + &quot;site/$header&quot; + site/menu
         title = &quot;My Groovy Web Site&quot;
    %]
</pre>
<p>The variable stash is localised once and then the templates specified are processed in order, all within that same variable context. This makes it slightly faster than specifying several separate &quot;INCLUDE&quot; directives (because you only clone the variable stash once instead of n times), but not quite as &quot;safe&quot; because any variable changes in the first file will be visible in the second, third and so on. This might be what you want, of course, but then again, it might not.</p> <h3>PROCESS</h3>
<p>The PROCESS directive is similar to &quot;INCLUDE&quot; but does not perform any localisation of variables before processing the template. Any changes made to variables within the included template will be visible in the including template.</p>

<pre>    [% foo = 10 %]
    foo is [% foo %]
    [% PROCESS bar %]
    foo is [% foo %]
    [% BLOCK bar %]
       [% foo = 20 %]
       changed foo to [% foo %]
    [% END %]
</pre>
<p>output:</p>

<pre>    foo is 10
       changed foo to 20
    foo is 20
</pre>
<p>Parameters may be specified in the &quot;PROCESS&quot; directive, but these too will become visible changes to current variable values.</p>

<pre>    [% foo = 10 %]
    foo is [% foo %]
    [% PROCESS bar
       foo = 20
    %]
    foo is [% foo %]
    [% BLOCK bar %]
       this is bar, foo is [% foo %]
    [% END %]
</pre>
<p>output:</p>

<pre>    foo is 10
       this is bar, foo is 20
    foo is 20
</pre>
<p>The &quot;PROCESS&quot; directive is slightly faster than &quot;INCLUDE&quot; because it avoids the need to localise (i.e. copy) the variable stash before processing the template. As with &quot;INSERT&quot; and &quot;INCLUDE&quot;, the first parameter does not need to be quoted as long as it contains only alphanumeric characters, underscores, periods or forward slashes. A &quot;$&quot; prefix can be used to explicitly indicate a variable which should be interpolated to provide the template name:</p>

<pre>    [% myheader = 'my/misc/header' %]
    [% PROCESS  myheader %]              # 'myheader'
    [% PROCESS $myheader %]              # 'my/misc/header'
</pre>
<p>As with &quot;INCLUDE&quot;, multiple templates can be specified, delimited by &quot;+&quot;, and are processed in order.</p>

<pre>    [% PROCESS html/header + my/header %]
</pre> <h3>WRAPPER</h3>
<p>It's not unusual to find yourself adding common headers and footers to pages or sub-sections within a page. Something like this:</p>

<pre>    [% INCLUDE section/header
       title = 'Quantum Mechanics'
    %]
       Quantum mechanics is a very interesting subject wish
       should prove easy for the layman to fully comprehend.
    [% INCLUDE section/footer %]
    [% INCLUDE section/header
       title = 'Desktop Nuclear Fusion for under $50'
    %]
       This describes a simple device which generates significant
       sustainable electrical power from common tap water by process
       of nuclear fusion.
    [% INCLUDE section/footer %]
</pre>
<p>The individual template components being included might look like these:</p>
<p>section/header:</p>

<pre>    &lt;p&gt;
    &lt;h2&gt;[% title %]&lt;/h2&gt;
</pre>
<p>section/footer:</p>

<pre>    &lt;/p&gt;
</pre>
<p>The &quot;WRAPPER&quot; directive provides a way of simplifying this a little. It encloses a block up to a matching &quot;END&quot; directive, which is first processed to generate some output. This is then passed to the named template file or &quot;BLOCK&quot; as the &quot;content&quot; variable.</p>

<pre>    [% WRAPPER section
       title = 'Quantum Mechanics'
    %]
       Quantum mechanics is a very interesting subject wish
       should prove easy for the layman to fully comprehend.
    [% END %]
    [% WRAPPER section
       title = 'Desktop Nuclear Fusion for under $50'
    %]
       This describes a simple device which generates significant
       sustainable electrical power from common tap water by process
       of nuclear fusion.
    [% END %]
</pre>
<p>The single 'section' template can then be defined as:</p>

<pre>    &lt;h2&gt;[% title %]&lt;/h2&gt;
    &lt;p&gt;
      [% content %]
    &lt;/p&gt;
</pre>
<p>Like other block directives, it can be used in side-effect notation:</p>

<pre>    [% INSERT legalese.txt WRAPPER big_bold_table %]
</pre>
<p>It's also possible to specify multiple templates to a &quot;WRAPPER&quot; directive. The specification order indicates outermost to innermost wrapper templates. For example, given the following template block definitions:</p>

<pre>    [% BLOCK bold   %]&lt;b&gt;[% content %]&lt;/b&gt;[% END %]
    [% BLOCK italic %]&lt;i&gt;[% content %]&lt;/i&gt;[% END %]
</pre>
<p>the directive</p>

<pre>    [% WRAPPER bold+italic %]Hello World[% END %]
</pre>
<p>would generate the following output:</p>

<pre>    &lt;b&gt;&lt;i&gt;Hello World&lt;/i&gt;&lt;/b&gt;
</pre> <h3>BLOCK</h3>
<p>The &quot;BLOCK&quot;...&quot;END&quot; construct can be used to define template component blocks which can be processed with the &quot;INCLUDE&quot;, &quot;PROCESS&quot; and &quot;WRAPPER&quot; directives.</p>

<pre>    [% BLOCK tabrow %]
    &lt;tr&gt;
      &lt;td&gt;[% name %]&lt;/td&gt;
      &lt;td&gt;[% email %]&lt;/td&gt;
    &lt;/tr&gt;
    [% END %]
    &lt;table&gt;
      [% PROCESS tabrow  name='Fred'  email='fred@nowhere.com' %]
      [% PROCESS tabrow  name='Alan'  email='alan@nowhere.com' %]
    &lt;/table&gt;
</pre>
<p>A &quot;BLOCK&quot; definition can be used before it is defined, as long as the definition resides in the same file. The block definition itself does not generate any output.</p>

<pre>    [% PROCESS tmpblk %]
    [% BLOCK tmpblk %] This is OK [% END %]
</pre>
<p>You can use an anonymous &quot;BLOCK&quot; to capture the output of a template fragment.</p>

<pre>    [% julius = BLOCK %]
       And Caesar's spirit, ranging for revenge,
       With Ate by his side come hot from hell,
       Shall in these confines with a monarch's voice
       Cry  'Havoc', and let slip the dogs of war;
       That this foul deed shall smell above the earth
       With carrion men, groaning for burial.
    [% END %]
</pre>
<p>Like a named block, it can contain any other template directives which are processed when the block is defined. The output generated by the block is then assigned to the variable &quot;julius&quot;.</p>
<p>Anonymous &quot;BLOCK&quot;s can also be used to define block macros. The enclosing block is processed each time the macro is called.</p>

<pre>    [% MACRO locate BLOCK %]
       The [% animal %] sat on the [% place %].
    [% END %]
    [% locate(animal='cat', place='mat') %]    # The cat sat on the mat
    [% locate(animal='dog', place='log') %]    # The dog sat on the log
</pre> <h2>Conditional Processing</h2> <h3>IF / UNLESS / ELSIF / ELSE</h3>
<p>The &quot;IF&quot; and &quot;UNLESS&quot; directives can be used to process or ignore a block based on some run-time condition.</p>

<pre>    [% IF frames %]
       [% INCLUDE frameset %]
    [% END %]
    [% UNLESS text_mode %]
       [% INCLUDE biglogo %]
    [% END %]
</pre>
<p>Multiple conditions may be joined with &quot;ELSIF&quot; and/or &quot;ELSE&quot; blocks.</p>

<pre>    [% IF age &lt; 10 %]
       Hello [% name %], does your mother know you're
       using her AOL account?
    [% ELSIF age &lt; 18 %]
       Sorry, you're not old enough to enter
       (and too dumb to lie about your age)
    [% ELSE %]
       Welcome [% name %].
    [% END %]
</pre>
<p>The following conditional and boolean operators may be used:</p>

<pre>    == != &lt; &lt;= &gt; &gt;= &amp;&amp; || ! and or not
</pre>
<p><b>Note:</b> Unlike Perl, the &quot;==&quot; and &quot;!=&quot; operators perform <b>string</b> comparison (equivalent to Perl's &quot;eq&quot; and &quot;ne&quot;). The other relational operators (&quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot;) perform numeric comparison as in Perl. This means &quot;[% 10 == &quot;10.0&quot; %]&quot; is <b>false</b> in the Template Toolkit (string &quot;10&quot; is not equal to string &quot;10.0&quot;), whereas it would be true in Perl.</p>
<p>Conditions may be arbitrarily complex and are evaluated with the same precedence as in Perl. Parenthesis may be used to explicitly determine evaluation order.</p>

<pre>    # ridiculously contrived complex example
    [% IF (name == 'admin' || uid &lt;= 0) &amp;&amp; mode == 'debug' %]
       I'm confused.
    [% ELSIF more &gt; less %]
       That's more or less correct.
    [% END %]
</pre>
<p>The &quot;and&quot;, &quot;or&quot; and &quot;not&quot; operator are provided as aliases for &quot;&amp;&amp;&quot;, &quot;||&quot; and &quot;!&quot;, respectively. Unlike Perl, which treats &quot;and&quot;, &quot;or&quot; and &quot;not&quot; as separate, lower-precedence versions of the other operators, the Template Toolkit performs a straightforward substitution of &quot;and&quot; for &quot;&amp;&amp;&quot;, and so on. That means that &quot;and&quot;, &quot;or&quot; and &quot;not&quot; have the same operator precedence as &quot;&amp;&amp;&quot;, &quot;||&quot; and &quot;!&quot;.</p> <h3>SWITCH / CASE</h3>
<p>The &quot;SWITCH&quot; / &quot;CASE&quot; construct can be used to perform a multi-way conditional test. The &quot;SWITCH&quot; directive expects an expression which is first evaluated and then compared against each CASE statement in turn. Each &quot;CASE&quot; directive should contain a single value or a list of values which should match. &quot;CASE&quot; may also be left blank or written as &quot;[% CASE DEFAULT %]&quot; to specify a default match. Only one &quot;CASE&quot; matches, there is no drop-through between &quot;CASE&quot; statements.</p>

<pre>    [% SWITCH myvar %]
    [%   CASE 'value1' %]
           ...
    [%   CASE ['value2', 'value3'] %]   # multiple values
           ...
    [%   CASE myhash.keys %]            # ditto
           ...
    [%   CASE %]                        # default
           ...
    [% END %]
</pre> <h2>Loop Processing</h2> <h3>FOREACH</h3>
<p>The &quot;FOREACH&quot; directive will iterate through the items in a list, processing the enclosed block for each one.</p>

<pre>    [% foo   = 'Foo'
       items = [ 'one', 'two', 'three' ]
    %]
    Things:
    [% FOREACH thing IN [ foo 'Bar' &quot;$foo Baz&quot; ] %]
       * [% thing %]
    [% END %]
    Items:
    [% FOREACH i IN items %]
       * [% i %]
    [% END %]
    Stuff:
    [% stuff = [ foo &quot;$foo Bar&quot; ] %]
    [% FOREACH s IN stuff %]
       * [% s %]
    [% END %]
</pre>
<p>output:</p>

<pre>    Things:
      * Foo
      * Bar
      * Foo Baz
    Items:
      * one
      * two
      * three
    Stuff:
      * Foo
      * Foo Bar
</pre>
<p>You can use also use &quot;=&quot; instead of &quot;IN&quot; if you prefer.</p>

<pre>    [% FOREACH i = items %]
</pre>
<p>When the &quot;FOREACH&quot; directive is used without specifying a target variable, any iterated values which are hash references will be automatically imported.</p>

<pre>    [% userlist = [
        { id =&gt; 'tom',   name =&gt; 'Thomas'  },
        { id =&gt; 'dick',  name =&gt; 'Richard'  },
        { id =&gt; 'larry', name =&gt; 'Lawrence' },
       ]
    %]
    [% FOREACH user IN userlist %]
       [% user.id %] [% user.name %]
    [% END %]
</pre>
<p>short form:</p>

<pre>    [% FOREACH userlist %]
       [% id %] [% name %]
    [% END %]
</pre>
<p>Note that this particular usage creates a localised variable context to prevent the imported hash keys from overwriting any existing variables. The imported definitions and any other variables defined in such a &quot;FOREACH&quot; loop will be lost at the end of the loop, when the previous context and variable values are restored.</p>
<p>However, under normal operation, the loop variable remains in scope after the &quot;FOREACH&quot; loop has ended (caveat: overwriting any variable previously in scope). This is useful as the loop variable is secretly an iterator object (see below) and can be used to analyse the last entry processed by the loop.</p>
<p>The &quot;FOREACH&quot; directive can also be used to iterate through the entries in a hash array. Each entry in the hash is returned in sorted order (based on the key) as a hash array containing 'key' and 'value' items.</p>

<pre>    [% users = {
         tom   =&gt; 'Thomas',
         dick  =&gt; 'Richard',
         larry =&gt; 'Lawrence',
       }
    %]
    [% FOREACH u IN users %]
       * [% u.key %] : [% u.value %]
    [% END %]
</pre>
<p>Output:</p>

<pre>       * dick : Richard
       * larry : Lawrence
       * tom : Thomas
</pre>
<p>The &quot;NEXT&quot; directive starts the next iteration in the &quot;FOREACH&quot; loop.</p>

<pre>    [% FOREACH user IN userlist %]
       [% NEXT IF user.isguest %]
       Name: [% user.name %]    Email: [% user.email %]
    [% END %]
</pre>
<p>The &quot;LAST&quot; directive can be used to prematurely exit the loop. &quot;BREAK&quot; is also provided as an alias for &quot;LAST&quot;.</p>

<pre>    [% FOREACH match IN results.nsort('score').reverse %]
       [% LAST IF match.score &lt; 50 %]
       [% match.score %] : [% match.url %]
    [% END %]
</pre>
<p>The &quot;FOREACH&quot; directive is implemented using the Template::Iterator module. A reference to the iterator object for a &quot;FOREACH&quot; directive is implicitly available in the &quot;loop&quot; variable. The following methods can be called on the &quot;loop&quot; iterator.</p>

<pre>    size()      number of elements in the list
    max()       index number of last element (size - 1)
    index()     index of current iteration from 0 to max()
    count()     iteration counter from 1 to size() (i.e. index() + 1)
    first()     true if the current iteration is the first
    last()      true if the current iteration is the last
    prev()      return the previous item in the list
    next()      return the next item in the list
</pre>
<p>See Template::Iterator for further details.</p>
<p>Example:</p>

<pre>    [% FOREACH item IN [ 'foo', 'bar', 'baz' ] -%]
       [%- &quot;&lt;ul&gt;\n&quot; IF loop.first %]
       &lt;li&gt;[% loop.count %]/[% loop.size %]: [% item %]
       [%- &quot;&lt;/ul&gt;\n&quot; IF loop.last %]
    [% END %]
</pre>
<p>Output:</p>

<pre>    &lt;ul&gt;
    &lt;li&gt;1/3: foo
    &lt;li&gt;2/3: bar
    &lt;li&gt;3/3: baz
    &lt;/ul&gt;
</pre>
<p>Nested loops will work as expected, with the &quot;loop&quot; variable correctly referencing the innermost loop and being restored to any previous value (i.e. an outer loop) at the end of the loop.</p>

<pre>    [% FOREACH group IN grouplist;
         # loop =&gt; group iterator
         &quot;Groups:\n&quot; IF loop.first;
         FOREACH user IN group.userlist;
            # loop =&gt; user iterator
            &quot;$loop.count: $user.name\n&quot;;
         END;
         # loop =&gt; group iterator
         &quot;End of Groups\n&quot; IF loop.last;
       END
    %]
</pre>
<p>The &quot;iterator&quot; plugin can also be used to explicitly create an iterator object. This can be useful within nested loops where you need to keep a reference to the outer iterator within the inner loop. The iterator plugin effectively allows you to create an iterator by a name other than &quot;loop&quot;. See Template::Plugin::Iterator for further details.</p>

<pre>    [% USE giter = iterator(grouplist) %]
    [% FOREACH group IN giter %]
       [% FOREACH user IN group.userlist %]
             user #[% loop.count %] in
             group [% giter.count %] is
             named [% user.name %]
       [% END %]
    [% END %]
</pre> <h3>WHILE</h3>
<p>The &quot;WHILE&quot; directive can be used to repeatedly process a template block while a conditional expression evaluates true. The expression may be arbitrarily complex as per &quot;IF&quot; / &quot;UNLESS&quot;.</p>

<pre>    [% WHILE total &lt; 100 %]
       ...
       [% total = calculate_new_total %]
    [% END %]
</pre>
<p>An assignment can be enclosed in parenthesis to evaluate the assigned value.</p>

<pre>    [% WHILE (user = get_next_user_record) %]
       [% user.name %]
    [% END %]
</pre>
<p>The &quot;NEXT&quot; directive can be used to start the next iteration of a &quot;WHILE&quot; loop and &quot;BREAK&quot; can be used to exit the loop, both as per &quot;FOREACH&quot;.</p>
<p>The Template Toolkit uses a failsafe counter to prevent runaway &quot;WHILE&quot; loops which would otherwise never terminate. If the loop exceeds 1000 iterations then an &quot;undef&quot; exception will be thrown, reporting the error:</p>

<pre>    WHILE loop terminated (&gt; 1000 iterations)
</pre>
<p>The $Template::Directive::WHILE_MAX variable controls this behaviour and can be set to a higher value if necessary.</p> <h2>Filters, Plugins, Macros and Perl</h2> <h3>FILTER</h3>
<p>The &quot;FILTER&quot; directive can be used to post-process the output of a block. A number of standard filters are provided with the Template Toolkit. The &quot;html&quot; filter, for example, escapes the '&lt;', '&gt;' and '&amp;' characters to prevent them from being interpreted as HTML tags or entity reference markers.</p>

<pre>    [% FILTER html %]
       HTML text may have &lt; and &gt; characters embedded
       which you want converted to the correct HTML entities.
    [% END %]
</pre>
<p>output:</p>

<pre>       HTML text may have &amp;lt; and &amp;gt; characters embedded
       which you want converted to the correct HTML entities.
</pre>
<p>The &quot;FILTER&quot; directive can also follow various other non-block directives. For example:</p>

<pre>    [% INCLUDE mytext FILTER html %]
</pre>
<p>The &quot;|&quot; character can also be used as an alias for &quot;FILTER&quot;.</p>

<pre>    [% INCLUDE mytext | html %]
</pre>
<p>Multiple filters can be chained together and will be called in sequence.</p>

<pre>    [% INCLUDE mytext FILTER html FILTER html_para %]
</pre>
<p>or</p>

<pre>    [% INCLUDE mytext | html | html_para %]
</pre>
<p>Filters come in two flavours, known as 'static' or 'dynamic'. A static filter is a simple subroutine which accepts a text string as the only argument and returns the modified text. The &quot;html&quot; filter is an example of a static filter, implemented as:</p>

<pre>    sub html_filter {
        my $text = shift;
        for ($text) {
            s/&amp;/&amp;amp;/g;
            s/&lt;/&amp;lt;/g;
            s/&gt;/&amp;gt;/g;
        }
        return $text;
    }
</pre>
<p>Dynamic filters can accept arguments which are specified when the filter is called from a template. The &quot;repeat&quot; filter is such an example, accepting a numerical argument which specifies the number of times that the input text should be repeated.</p>

<pre>    [% FILTER repeat(3) %]blah [% END %]
</pre>
<p>output:</p>

<pre>    blah blah blah
</pre>
<p>These are implemented as filter 'factories'. The factory subroutine is passed a reference to the current Template::Context object along with any additional arguments specified. It should then return a subroutine reference (e.g. a closure) which implements the filter. The &quot;repeat&quot; filter factory is implemented like this:</p>

<pre>    sub repeat_filter_factory {
        my ($context, $iter) = @_;
        $iter = 1 unless defined $iter;
        return sub {
            my $text = shift;
            $text = '' unless defined $text;
            return join('\n', $text) x $iter;
        }
    }
</pre>
<p>The &quot;FILTERS&quot; option, described in Template::Manual::Config, allows custom filters to be defined when a Template object is instantiated. The <b>define_filter()</b> method allows further filters to be defined at any time.</p>
<p>When using a filter, it is possible to assign an alias to it for further use. This is most useful for dynamic filters that you want to re-use with the same configuration.</p>

<pre>    [% FILTER echo = repeat(2) %]
    Is there anybody out there?
    [% END %]
    [% FILTER echo %]
    Mother, should I build a wall?
    [% END %]
</pre>
<p>Output:</p>

<pre>    Is there anybody out there?
    Is there anybody out there?
    Mother, should I build a wall?
    Mother, should I build a wall?
</pre>
<p>The &quot;FILTER&quot; directive automatically quotes the name of the filter. As with &quot;INCLUDE&quot; et al, you can use a variable to provide the name of the filter, prefixed by &quot;$&quot;.</p>

<pre>    [% myfilter = 'html' %]
    [% FILTER $myfilter %]      # same as [% FILTER html %]
       ...
    [% END %]
</pre>
<p>A template variable can also be used to define a static filter subroutine. However, the Template Toolkit will automatically call any subroutine bound to a variable and use the value returned. Thus, the above example could be implemented as:</p>

<pre>    my $vars = {
        myfilter =&gt; sub { return 'html' },
    };
</pre>
<p>template:</p>

<pre>    [% FILTER $myfilter %]      # same as [% FILTER html %]
       ...
    [% END %]
</pre>
<p>To define a template variable that evaluates to a subroutine reference that can be used by the &quot;FILTER&quot; directive, you should create a subroutine that, when called automatically by the Template Toolkit, returns another subroutine reference which can then be used to perform the filter operation. Note that only static filters can be implemented in this way.</p>

<pre>    my $vars = {
        myfilter =&gt; sub { \&amp;my_filter_sub },
    };
    sub my_filter_sub {
        my $text = shift;
        # do something
        return $text;
    }
</pre>
<p>template:</p>

<pre>    [% FILTER $myfilter %]
       ...
    [% END %]
</pre>
<p>Alternately, you can bless a subroutine reference into a class (any class will do) to fool the Template Toolkit into thinking it's an object rather than a subroutine. This will then bypass the automatic &quot;call-a-subroutine-to-return-a-value&quot; magic.</p>

<pre>    my $vars = {
        myfilter =&gt; bless(\&amp;my_filter_sub, 'anything_you_like'),
    };
</pre>
<p>template:</p>

<pre>    [% FILTER $myfilter %]
       ...
    [% END %]
</pre>
<p>Filters bound to template variables remain local to the variable context in which they are defined. That is, if you define a filter in a &quot;PERL&quot; block within a template that is loaded via &quot;INCLUDE&quot;, then the filter definition will only exist until the end of that template when the stash is delocalised, restoring the previous variable state. If you want to define a filter which persists for the lifetime of the processor, or define additional dynamic filter factories, then you can call the <b>define_filter()</b> method on the current Template::Context object.</p>
<p>See Template::Manual::Filters for a complete list of available filters, their descriptions and examples of use.</p> <h3>USE</h3>
<p>The &quot;USE&quot; directive can be used to load and initialise &quot;plugin&quot; extension modules.</p>

<pre>    [% USE myplugin %]
</pre>
<p>A plugin is a regular Perl module that conforms to a particular object-oriented interface, allowing it to be loaded into and used automatically by the Template Toolkit. For details of this interface and information on writing plugins, consult Template::Plugin.</p>
<p>A number of standard plugins are included with the Template Toolkit (see below and Template::Manual::Plugins). The names of these standard plugins are case insensitive.</p>

<pre>    [% USE CGI   %]        # =&gt; Template::Plugin::CGI
    [% USE Cgi   %]        # =&gt; Template::Plugin::CGI
    [% USE cgi   %]        # =&gt; Template::Plugin::CGI
</pre>
<p>You can also define further plugins using the &quot;PLUGINS&quot; option.</p>

<pre>    my $tt = Template-&gt;new({
        PLUGINS =&gt; {
            foo =&gt; 'My::Plugin::Foo',
            bar =&gt; 'My::Plugin::Bar',
        },
    });
</pre>
<p>The recommended convention is to specify these plugin names in lower case. The Template Toolkit first looks for an exact case-sensitive match and then tries the lower case conversion of the name specified.</p>

<pre>    [% USE Foo %]      # look for 'Foo' then 'foo'
</pre>
<p>If you define all your &quot;PLUGINS&quot; with lower case names then they will be located regardless of how the user specifies the name in the &quot;USE&quot; directive. If, on the other hand, you define your &quot;PLUGINS&quot; with upper or mixed case names then the name specified in the &quot;USE&quot; directive must match the case exactly.</p>
<p>If the plugin isn't defined in either the standard plugins ($Template::Plugins::STD_PLUGINS) or via the &quot;PLUGINS&quot; option, then the &quot;PLUGIN_BASE&quot; is searched.</p>
<p>In this case the plugin name <i>is</i> case-sensitive. It is appended to each of the &quot;PLUGIN_BASE&quot; module namespaces in turn (default: &quot;Template::Plugin&quot;) to construct a full module name which it attempts to locate and load. Any periods, '&quot;.&quot;', in the name will be converted to '&quot;::&quot;'.</p>

<pre>    [% USE MyPlugin %]     #  =&gt; Template::Plugin::MyPlugin
    [% USE Foo.Bar  %]     #  =&gt; Template::Plugin::Foo::Bar
</pre>
<p>The &quot;LOAD_PERL&quot; option (disabled by default) provides a further way by which external Perl modules may be loaded. If a regular Perl module (i.e. not a &quot;Template::Plugin::*&quot; or other module relative to some &quot;PLUGIN_BASE&quot;) supports an object-oriented interface and a new() constructor then it can be loaded and instantiated automatically. The following trivial example shows how the IO::File module might be used.</p>

<pre>    [% USE file = IO.File('/tmp/mydata') %]
    [% WHILE (line = file.getline) %]
       &lt;!-- [% line %] --&gt;
    [% END %]
</pre>
<p>Any additional parameters supplied in parenthesis after the plugin name will be also be passed to the new() constructor. A reference to the current Template::Context object is passed as the first parameter.</p>

<pre>    [% USE MyPlugin('foo', 123) %]
</pre>
<p>equivalent to:</p>

<pre>    Template::Plugin::MyPlugin-&gt;new($context, 'foo', 123);
</pre>
<p>The only exception to this is when a module is loaded via the &quot;LOAD_PERL&quot; option. In this case the $context reference is <i>not</i> passed to the new() constructor. This is based on the assumption that the module is a regular Perl module rather than a Template Toolkit plugin so isn't expecting a context reference and wouldn't know what to do with it anyway.</p>
<p>Named parameters may also be specified. These are collated into a hash which is passed by reference as the last parameter to the constructor, as per the general code calling interface.</p>

<pre>    [% USE url('/cgi-bin/foo', mode='submit', debug=1) %]
</pre>
<p>equivalent to:</p>

<pre>    Template::Plugin::URL-&gt;new(
        $context,
        '/cgi-bin/foo'
        { mode =&gt; 'submit', debug =&gt; 1 }
    );
</pre>
<p>The plugin may represent any data type; a simple variable, hash, list or code reference, but in the general case it will be an object reference. Methods can be called on the object (or the relevant members of the specific data type) in the usual way:</p>

<pre>    [% USE table(mydata, rows=3) %]
    [% FOREACH row IN table.rows %]
       &lt;tr&gt;
       [% FOREACH item IN row %]
        &lt;td&gt;[% item %]&lt;/td&gt;
       [% END %]
       &lt;/tr&gt;
    [% END %]
</pre>
<p>An alternative name may be provided for the plugin by which it can be referenced:</p>

<pre>    [% USE scores = table(myscores, cols=5) %]
    [% FOREACH row IN scores.rows %]
       ...
    [% END %]
</pre>
<p>You can use this approach to create multiple plugin objects with different configurations. This example shows how the format plugin is used to create sub-routines bound to variables for formatting text as per printf().</p>

<pre>    [% USE bold = format('&lt;b&gt;%s&lt;/b&gt;') %]
    [% USE ital = format('&lt;i&gt;%s&lt;/i&gt;') %]
    [% bold('This is bold')   %]
    [% ital('This is italic') %]
</pre>
<p>Output:</p>

<pre>    &lt;b&gt;This is bold&lt;/b&gt;
    &lt;i&gt;This is italic&lt;/i&gt;
</pre>
<p>This next example shows how the URL plugin can be used to build dynamic URLs from a base part and optional query parameters.</p>

<pre>    [% USE mycgi = URL('/cgi-bin/foo.pl', debug=1) %]
    &lt;a href=&quot;[% mycgi %]&quot;&gt;...
    &lt;a href=&quot;[% mycgi(mode='submit') %]&quot;...
</pre>
<p>Output:</p>

<pre>    &lt;a href=&quot;/cgi-bin/foo.pl?debug=1&quot;&gt;...
    &lt;a href=&quot;/cgi-bin/foo.pl?mode=submit&amp;debug=1&quot;&gt;...
</pre>
<p>The CGI plugin is an example of one which delegates to another Perl module. In this case, to Lincoln Stein's &quot;CGI&quot; module. All of the methods provided by the &quot;CGI&quot; module are available via the plugin.</p>

<pre>    [% USE CGI;
       CGI.start_form;
       CGI.checkbox_group( name   = 'colours',
                           values = [ 'red' 'green' 'blue' ] );
       CGI.popup_menu( name   = 'items',
                       values = [ 'foo' 'bar' 'baz' ] );
       CGI.end_form
    %]
</pre>
<p>See Template::Manual::Plugins for more information on the plugins distributed with the toolkit or available from CPAN.</p> <h3>MACRO</h3>
<p>The &quot;MACRO&quot; directive allows you to define a directive or directive block which is then evaluated each time the macro is called.</p>

<pre>    [% MACRO header INCLUDE header %]
</pre>
<p>Calling the macro as:</p>

<pre>    [% header %]
</pre>
<p>is then equivalent to:</p>

<pre>    [% INCLUDE header %]
</pre>
<p>Macros can be passed named parameters when called. These values remain local to the macro.</p>

<pre>    [% header(title='Hello World') %]
</pre>
<p>equivalent to:</p>

<pre>    [% INCLUDE header title='Hello World' %]
</pre>
<p>A &quot;MACRO&quot; definition may include parameter names. Values passed to the macros are then mapped to these local variables. Other named parameters may follow these.</p>

<pre>    [% MACRO header(title) INCLUDE header %]
    [% header('Hello World') %]
    [% header('Hello World', bgcol='#123456') %]
</pre>
<p>equivalent to:</p>

<pre>    [% INCLUDE header title='Hello World' %]
    [% INCLUDE header title='Hello World' bgcol='#123456' %]
</pre>
<p>Here's another example, defining a macro for display numbers in comma-delimited groups of 3, using the chunk and join virtual method.</p>

<pre>    [% MACRO number(n) GET n.chunk(-3).join(',') %]
    [% number(1234567) %]    # 1,234,567
</pre>
<p>A &quot;MACRO&quot; may precede any directive and must conform to the structure of the directive.</p>

<pre>    [% MACRO header IF frames %]
       [% INCLUDE frames/header %]
    [% ELSE %]
       [% INCLUDE header %]
    [% END %]
    [% header %]
</pre>
<p>A &quot;MACRO&quot; may also be defined as an anonymous &quot;BLOCK&quot;. The block will be evaluated each time the macro is called.</p>

<pre>    [% MACRO header BLOCK %]
       ...content...
    [% END %]
    [% header %]
</pre>
<p>If you've got the &quot;EVAL_PERL&quot; option set, then you can even define a &quot;MACRO&quot; as a &quot;PERL&quot; block (see below):</p>

<pre>    [% MACRO triple(n) PERL %]
         my $n = $stash-&gt;get('n');
         print $n * 3;
    [% END -%]
</pre> <h3>PERL</h3>
<p>(for the advanced reader)</p>
<p>The &quot;PERL&quot; directive is used to mark the start of a block which contains Perl code for evaluation. The &quot;EVAL_PERL&quot; option must be enabled for Perl code to be evaluated or a &quot;perl&quot; exception will be thrown with the message '&quot;EVAL_PERL not set&quot;'.</p>
<p>Perl code is evaluated in the &quot;Template::Perl&quot; package. The $context package variable contains a reference to the current Template::Context object. This can be used to access the functionality of the Template Toolkit to process other templates, load plugins, filters, etc. See Template::Context for further details.</p>

<pre>    [% PERL %]
       print $context-&gt;include('myfile');
    [% END %]
</pre>
<p>The $stash variable contains a reference to the top-level stash object which manages template variables. Through this, variable values can be retrieved and updated. See Template::Stash for further details.</p>

<pre>    [% PERL %]
       $stash-&gt;set(foo =&gt; 'bar');
       print &quot;foo value: &quot;, $stash-&gt;get('foo');
    [% END %]
</pre>
<p>Output:</p>

<pre>    foo value: bar
</pre>
<p>Output is generated from the &quot;PERL&quot; block by calling print(). Note that the &quot;Template::Perl::PERLOUT&quot; handle is selected (tied to an output buffer) instead of &quot;STDOUT&quot;.</p>

<pre>    [% PERL %]
       print &quot;foo\n&quot;;                           # OK
       print PERLOUT &quot;bar\n&quot;;                   # OK, same as above
       print Template::Perl::PERLOUT &quot;baz\n&quot;;   # OK, same as above
       print STDOUT &quot;qux\n&quot;;                    # WRONG!
    [% END %]
</pre>
<p>The &quot;PERL&quot; block may contain other template directives. These are processed before the Perl code is evaluated.</p>

<pre>    [% name = 'Fred Smith' %]
    [% PERL %]
       print &quot;[% name %]\n&quot;;
    [% END %]
</pre>
<p>Thus, the Perl code in the above example is evaluated as:</p>

<pre>    print &quot;Fred Smith\n&quot;;
</pre>
<p>Exceptions may be thrown from within &quot;PERL&quot; blocks using die(). They will be correctly caught by enclosing &quot;TRY&quot; blocks.</p>

<pre>    [% TRY %]
       [% PERL %]
          die &quot;nothing to live for\n&quot;;
       [% END %]
    [% CATCH %]
       error: [% error.info %]
    [% END %]
</pre>
<p>output: <br/> error: nothing to live for</p> <h3>RAWPERL</h3>
<p>(for the very advanced reader)</p>
<p>The Template Toolkit parser reads a source template and generates the text of a Perl subroutine as output. It then uses eval() to evaluate it into a subroutine reference. This subroutine is then called to process the template, passing a reference to the current Template::Context object through which the functionality of the Template Toolkit can be accessed. The subroutine reference can be cached, allowing the template to be processed repeatedly without requiring any further parsing.</p>
<p>For example, a template such as:</p>

<pre>    [% PROCESS header %]
    The [% animal %] sat on the [% location %]
    [% PROCESS footer %]
</pre>
<p>is converted into the following Perl subroutine definition:</p>

<pre>    sub {
        my $context = shift;
        my $stash   = $context-&gt;stash;
        my $output  = '';
        my $error;
        eval { BLOCK: {
            $output .=  $context-&gt;process('header');
            $output .=  &quot;The &quot;;
            $output .=  $stash-&gt;get('animal');
            $output .=  &quot; sat on the &quot;;
            $output .=  $stash-&gt;get('location');
            $output .=  $context-&gt;process('footer');
            $output .=  &quot;\n&quot;;
        } };
        if ($@) {
            $error = $context-&gt;catch($@, \$output);
            die $error unless $error-&gt;type eq 'return';
        }
        return $output;
    }
</pre>
<p>To examine the Perl code generated, such as in the above example, set the $Template::Parser::DEBUG package variable to any true value. You can also set the $Template::Directive::PRETTY variable true to have the code formatted in a readable manner for human consumption. The source code for each generated template subroutine will be printed to &quot;STDERR&quot; on compilation (i.e. the first time a template is used).</p>

<pre>    $Template::Parser::DEBUG = 1;
    $Template::Directive::PRETTY = 1;
    $template-&gt;process($file, $vars)
        || die $template-&gt;error(), &quot;\n&quot;;
</pre>
<p>The &quot;PERL&quot; ... &quot;END&quot; construct allows Perl code to be embedded into a template when the &quot;EVAL_PERL&quot; option is set. It is evaluated at &quot;runtime&quot; using eval() each time the template subroutine is called. This is inherently flexible, but not as efficient as it could be, especially in a persistent server environment where a template may be processed many times.</p>
<p>The &quot;RAWPERL&quot; directive allows you to write Perl code that is integrated directly into the generated Perl subroutine text. It is evaluated once at compile time and is stored in cached form as part of the compiled template subroutine. This makes &quot;RAWPERL&quot; blocks more efficient than &quot;PERL&quot; blocks.</p>
<p>The downside is that you must code much closer to the metal. For example, in a &quot;PERL&quot; block you can call <b>print()</b> to generate some output. &quot;RAWPERL&quot; blocks don't afford such luxury. The code is inserted directly into the generated subroutine text and should conform to the convention of appending to the $output variable.</p>

<pre>    [% PROCESS  header %]
    [% RAWPERL %]
       $output .= &quot;Some output\n&quot;;
       ...
       $output .= &quot;Some more output\n&quot;;
    [% END %]
</pre>
<p>The critical section of the generated subroutine for this example would then look something like:</p>

<pre>    ...
    eval { BLOCK: {
        $output .=  $context-&gt;process('header');
        $output .=  &quot;\n&quot;;
        $output .= &quot;Some output\n&quot;;
        ...
        $output .= &quot;Some more output\n&quot;;
        $output .=  &quot;\n&quot;;
    } };
    ...
</pre>
<p>As with &quot;PERL&quot; blocks, the $context and $stash references are pre-defined and available for use within &quot;RAWPERL&quot; code.</p> <h2>Exception Handling and Flow Control</h2> <h3>TRY / THROW / CATCH / FINAL</h3>
<p>(more advanced material)</p>
<p>The Template Toolkit supports fully functional, nested exception handling. The &quot;TRY&quot; directive introduces an exception handling scope which continues until the matching &quot;END&quot; directive. Any errors that occur within that block will be caught and can be handled by one of the &quot;CATCH&quot; blocks defined.</p>

<pre>    [% TRY %]
       ...blah...blah...
       [% CALL somecode %]
       ...etc...
       [% INCLUDE someblock %]
       ...and so on...
    [% CATCH %]
       An error occurred!
    [% END %]
</pre>
<p>Errors are raised as exceptions (objects of the Template::Exception class) which contain two fields: &quot;type&quot; and &quot;info&quot;. The exception &quot;type&quot; is used to indicate the kind of error that occurred. It is a simple text string which can contain letters, numbers, '&quot;_&quot;' or '&quot;.&quot;'. The &quot;info&quot; field contains an error message indicating what actually went wrong. Within a catch block, the exception object is aliased to the &quot;error&quot; variable. You can access the &quot;type&quot; and &quot;info&quot; fields directly.</p>

<pre>    [% mydsn = 'dbi:MySQL:foobar' %]
    ...
    [% TRY %]
       [% USE DBI(mydsn) %]
    [% CATCH %]
       ERROR! Type: [% error.type %]
              Info: [% error.info %]
    [% END %]
</pre>
<p>output (assuming a non-existent database called '&quot;foobar&quot;'):</p>

<pre>    ERROR!  Type: DBI
            Info: Unknown database &quot;foobar&quot;
</pre>
<p>The &quot;error&quot; variable can also be specified by itself and will return a string of the form &quot;&quot;$type error - $info&quot;&quot;.</p>

<pre>    ...
    [% CATCH %]
    ERROR: [% error %]
    [% END %]
</pre>
<p>Output:</p>

<pre>    ERROR: DBI error - Unknown database &quot;foobar&quot;
</pre>
<p>Each &quot;CATCH&quot; block may be specified with a particular exception type denoting the kind of error that it should catch. Multiple &quot;CATCH&quot; blocks can be provided to handle different types of exception that may be thrown in the &quot;TRY&quot; block. A &quot;CATCH&quot; block specified without any type, as in the previous example, is a default handler which will catch any otherwise uncaught exceptions. This can also be specified as &quot;[% CATCH DEFAULT %]&quot;.</p>

<pre>    [% TRY %]
       [% INCLUDE myfile %]
       [% USE DBI(mydsn) %]
       [% CALL somecode %]
    [% CATCH file %]
       File Error! [% error.info %]
    [% CATCH DBI %]
       [% INCLUDE database/error.html %]
    [% CATCH %]
       [% error %]
    [% END %]
</pre>
<p>Remember that you can specify multiple directives within a single tag, each delimited by '&quot;;&quot;'. So the above example can be written more concisely as:</p>

<pre>    [% TRY;
           INCLUDE myfile;
           USE DBI(mydsn);
           CALL somecode;
       CATCH file;
           &quot;File Error! $error.info&quot;;
       CATCH DBI;
           INCLUDE database/error.html;
       CATCH;
           error;
       END
    %]
</pre>
<p>The &quot;DBI&quot; plugin throws exceptions of the &quot;DBI&quot; type (in case that wasn't already obvious). The other specific exception caught here is of the &quot;file&quot; type.</p>
<p>A &quot;file&quot; exception is automatically thrown by the Template Toolkit when it can't find a file, or fails to load, parse or process a file that has been requested by an &quot;INCLUDE&quot;, &quot;PROCESS&quot;, &quot;INSERT&quot; or &quot;WRAPPER&quot; directive. If &quot;myfile&quot; can't be found in the example above, the &quot;[% INCLUDE myfile %]&quot; directive will raise a &quot;file&quot; exception which is then caught by the &quot;[% CATCH file %]&quot; block. The output generated would be:</p>

<pre>    File Error! myfile: not found
</pre>
<p>Note that the &quot;DEFAULT&quot; option (disabled by default) allows you to specify a default file to be used any time a template file can't be found. This will prevent file exceptions from ever being raised when a non-existent file is requested (unless, of course, the &quot;DEFAULT&quot; file your specify doesn't exist). Errors encountered once the file has been found (i.e. read error, parse error) will be raised as file exceptions as per usual.</p>
<p>Uncaught exceptions (i.e. if the &quot;TRY&quot; block doesn't have a type specific or default &quot;CATCH&quot; handler) may be caught by enclosing &quot;TRY&quot; blocks which can be nested indefinitely across multiple templates. If the error isn't caught at any level then processing will stop and the Template <b>process()</b> method will return a false value to the caller. The relevant Template::Exception object can be retrieved by calling the <b>error()</b> method.</p>

<pre>    [% TRY %]
       ...
       [% TRY %]
          [% INCLUDE $user.header %]
       [% CATCH file %]
          [% INCLUDE header %]
       [% END %]
       ...
    [% CATCH DBI %]
       [% INCLUDE database/error.html %]
    [% END %]
</pre>
<p>In this example, the inner &quot;TRY&quot; block is used to ensure that the first &quot;INCLUDE&quot; directive works as expected. We're using a variable to provide the name of the template we want to include, &quot;user.header&quot;, and it's possible this contains the name of a non-existent template, or perhaps one containing invalid template directives. If the &quot;INCLUDE&quot; fails with a &quot;file&quot; error then we &quot;CATCH&quot; it in the inner block and &quot;INCLUDE&quot; the default &quot;header&quot; file instead. Any &quot;DBI&quot; errors that occur within the scope of the outer &quot;TRY&quot; block will be caught in the relevant &quot;CATCH&quot; block, causing the &quot;database/error.html&quot; template to be processed. Note that included templates inherit all currently defined template variable so these error files can quite happily access the &lt;error&gt; variable to retrieve information about the currently caught exception. For example, the &quot;database/error.html&quot; template might look like this:</p>

<pre>    &lt;h2&gt;Database Error&lt;/h2&gt;
    A database error has occurred: [% error.info %]
</pre>
<p>You can also specify a &quot;FINAL&quot; block. This is always processed regardless of the outcome of the &quot;TRY&quot; and/or &quot;CATCH&quot; blocks. If an exception is uncaught then the &quot;FINAL&quot; block is processed before jumping to the enclosing block or returning to the caller.</p>

<pre>    [% TRY %]
       ...
    [% CATCH this %]
       ...
    [% CATCH that %]
       ...
    [% FINAL %]
       All done!
    [% END %]
</pre>
<p>The output from the &quot;TRY&quot; block is left intact up to the point where an exception occurs. For example, this template:</p>

<pre>    [% TRY %]
       This gets printed
       [% THROW food 'carrots' %]
       This doesn't
    [% CATCH food %]
       culinary delights: [% error.info %]
    [% END %]
</pre>
<p>generates the following output:</p>

<pre>    This gets printed
    culinary delights: carrots
</pre>
<p>The &quot;CLEAR&quot; directive can be used in a &quot;CATCH&quot; or &quot;FINAL&quot; block to clear any output created in the &quot;TRY&quot; block.</p>

<pre>    [% TRY %]
       This gets printed
       [% THROW food 'carrots' %]
       This doesn't
    [% CATCH food %]
       [% CLEAR %]
       culinary delights: [% error.info %]
    [% END %]
</pre>
<p>Output:</p>

<pre>    culinary delights: carrots
</pre>
<p>Exception types are hierarchical, with each level being separated by the familiar dot operator. A &quot;DBI.connect&quot; exception is a more specific kind of &quot;DBI&quot; error. Similarly, an &quot;example.error.barf&quot; is a more specific kind of &quot;example.error&quot; type which itself is also a &quot;example&quot; error.</p>
<p>A &quot;CATCH&quot; handler that specifies a general exception type (such as &quot;DBI&quot; or &quot;example.error&quot;) will also catch more specific types that have the same prefix as long as a more specific handler isn't defined. Note that the order in which &quot;CATCH&quot; handlers are defined is irrelevant; a more specific handler will always catch an exception in preference to a more generic or default one.</p>

<pre>    [% TRY %]
       ...
    [% CATCH DBI ;
         INCLUDE database/error.html ;
       CATCH DBI.connect ;
         INCLUDE database/connect.html ;
       CATCH ;
         INCLUDE error.html ;
       END
    %]
</pre>
<p>In this example, a &quot;DBI.connect&quot; error has it's own handler, a more general &quot;DBI&quot; block is used for all other &quot;DBI&quot; or &quot;DBI.*&quot; errors and a default handler catches everything else.</p>
<p>Exceptions can be raised in a template using the &quot;THROW&quot; directive. The first parameter is the exception type which doesn't need to be quoted (but can be, it's the same as &quot;INCLUDE&quot;) followed by the relevant error message which can be any regular value such as a quoted string, variable, etc.</p>

<pre>    [% THROW food &quot;Missing ingredients: $recipe.error&quot; %]
    [% THROW user.login 'no user id: please login' %]
    [% THROW $myerror.type &quot;My Error: $myerror.info&quot; %]
</pre>
<p>It's also possible to specify additional positional or named parameters to the &quot;THROW&quot; directive if you want to pass more than just a simple message back as the error info field.</p>

<pre>    [% THROW food 'eggs' 'flour' msg='Missing Ingredients' %]
</pre>
<p>In this case, the error &quot;info&quot; field will be a hash array containing the named arguments and an &quot;args&quot; item which contains a list of the positional arguments.</p>

<pre>    type =&gt; 'food',
    info =&gt; {
        msg  =&gt; 'Missing Ingredients',
        args =&gt; ['eggs', 'flour'],
    }
</pre>
<p>In addition to specifying individual positional arguments as &quot;[% error.info.args.n %]&quot;, the &quot;info&quot; hash contains keys directly pointing to the positional arguments, as a convenient shortcut.</p>

<pre>    [% error.info.0 %]   # same as [% error.info.args.0 %]
</pre>
<p>Exceptions can also be thrown from Perl code which you've bound to template variables, or defined as a plugin or other extension. To raise an exception, call die() passing a reference to a Template::Exception object as the argument. This will then be caught by any enclosing &quot;TRY&quot; blocks from where the code was called.</p>

<pre>    use Template::Exception;
    ...
    my $vars = {
        foo =&gt; sub {
            # ... do something ...
            die Template::Exception-&gt;new('myerr.naughty',
                                         'Bad, bad error');
        },
    };
</pre>
<p>Template:</p>

<pre>    [% TRY %]
       [% foo %]
    [% CATCH myerr ;
         &quot;Error: $error&quot; ;
       END
    %]
</pre>
<p>Output:</p>

<pre>    Error: myerr.naughty error - Bad, bad error
</pre>
<p>The &quot;info&quot; field can also be a reference to another object or data structure, if required.</p>

<pre>    die Template::Exception-&gt;new('myerror', {
        module =&gt; 'foo.pl',
        errors =&gt; [ 'bad permissions', 'naughty boy' ],
    });
</pre>
<p>Later, in a template:</p>

<pre>    [% TRY %]
       ...
    [% CATCH myerror %]
       [% error.info.errors.size or 'no';
          error.info.errors.size == 1 ? ' error' : ' errors' %]
       in [% error.info.module %]:
          [% error.info.errors.join(', ') %].
    [% END %]
</pre>
<p>Generating the output:</p>

<pre>       2 errors in foo.pl:
          bad permissions, naughty boy.
</pre>
<p>You can also call die() with a single string, as is common in much existing Perl code. This will automatically be converted to an exception of the '&quot;undef&quot;' type (that's the literal string '&quot;undef&quot;', not the undefined value). If the string isn't terminated with a newline then Perl will append the familiar &quot; at $file line $line&quot; message.</p>

<pre>    sub foo {
        # ... do something ...
        die &quot;I'm sorry, Dave, I can't do that\n&quot;;
    }
</pre>
<p>If you're writing a plugin, or some extension code that has the current Template::Context in scope (you can safely skip this section if this means nothing to you) then you can also raise an exception by calling the context <b>throw()</b> method. You can pass it an Template::Exception object reference, a pair of &quot;($type, $info)&quot; parameters or just an $info string to create an exception of '&quot;undef&quot;' type.</p>

<pre>    $context-&gt;throw($e);            # exception object
    $context-&gt;throw('Denied');      # 'undef' type
    $context-&gt;throw('user.passwd', 'Bad Password');
</pre> <h3>NEXT</h3>
<p>The &quot;NEXT&quot; directive can be used to start the next iteration of a &quot;FOREACH&quot; or &quot;WHILE&quot; loop.</p>

<pre>    [% FOREACH user IN users %]
       [% NEXT IF user.isguest %]
       Name: [% user.name %]    Email: [% user.email %]
    [% END %]
</pre> <h3>LAST</h3>
<p>The &quot;LAST&quot; directive can be used to prematurely exit a &quot;FOREACH&quot; or &quot;WHILE&quot; loop.</p>

<pre>    [% FOREACH user IN users %]
       Name: [% user.name %]    Email: [% user.email %]
       [% LAST IF some.condition %]
    [% END %]
</pre>
<p>&quot;BREAK&quot; can also be used as an alias for &quot;LAST&quot;.</p> <h3>RETURN</h3>
<p>The &quot;RETURN&quot; directive can be used to stop processing the current template and return to the template from which it was called, resuming processing at the point immediately after the &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive. If there is no enclosing template then the Template <b>process()</b> method will return to the calling code with a true value.</p>

<pre>    Before
    [% INCLUDE half_wit %]
    After
    [% BLOCK half_wit %]
    This is just half...
    [% RETURN %]
    ...a complete block
    [% END %]
</pre>
<p>Output:</p>

<pre>    Before
    This is just half...
    After
</pre> <h3>STOP</h3>
<p>The &quot;STOP&quot; directive can be used to indicate that the processor should stop gracefully without processing any more of the template document. This is a planned stop and the Template <b>process()</b> method will return a <b>true</b> value to the caller. This indicates that the template was processed successfully according to the directives within it.</p>

<pre>    [% IF something.terrible.happened %]
       [% INCLUDE fatal/error.html %]
       [% STOP %]
    [% END %]
    [% TRY %]
       [% USE DBI(mydsn) %]
       ...
    [% CATCH DBI.connect %]
       &lt;h1&gt;Cannot connect to the database: [% error.info %]&lt;/h1&gt;
       &lt;p&gt;
         We apologise for the inconvenience.
       &lt;/p&gt;
       [% INCLUDE footer %]
       [% STOP %]
    [% END %]
</pre> <h3>CLEAR</h3>
<p>The &quot;CLEAR&quot; directive can be used to clear the output buffer for the current enclosing block. It is most commonly used to clear the output generated from a &quot;TRY&quot; block up to the point where the error occurred.</p>

<pre>    [% TRY %]
       blah blah blah            # this is normally left intact
       [% THROW some 'error' %]  # up to the point of error
       ...
    [% CATCH %]
       [% CLEAR %]               # clear the TRY output
       [% error %]               # print error string
    [% END %]
</pre> <h2>Miscellaneous</h2> <h3>META</h3>
<p>The &quot;META&quot; directive allows simple metadata items to be defined within a template. These are evaluated when the template is parsed and as such may only contain simple values (e.g. it's not possible to interpolate other variables values into &quot;META&quot; variables).</p>

<pre>    [% META
       title   = 'The Cat in the Hat'
       author  = 'Dr. Seuss'
       version = 1.23
    %]
</pre>
<p>The &quot;template&quot; variable contains a reference to the main template being processed. These metadata items may be retrieved as attributes of the template.</p>

<pre>    &lt;h1&gt;[% template.title %]&lt;/h1&gt;
    &lt;h2&gt;[% template.author %]&lt;/h2&gt;
</pre>
<p>The &quot;name&quot; and &quot;modtime&quot; metadata items are automatically defined for each template to contain its name and modification time in seconds since the epoch.</p>

<pre>    [% USE date %]              # use Date plugin to format time
    ...
    [% template.name %] last modified
    at [% date.format(template.modtime) %]
</pre>
<p>The &quot;PRE_PROCESS&quot; and &quot;POST_PROCESS&quot; options allow common headers and footers to be added to all templates. The &quot;template&quot; reference is correctly defined when these templates are processed, allowing headers and footers to reference metadata items from the main template.</p>

<pre>    $template = Template-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    });
    $template-&gt;process('cat_in_hat');
</pre>
<p>header:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% template.title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
</pre>
<p>cat_in_hat:</p>

<pre>    [% META
         title   = 'The Cat in the Hat'
         author  = 'Dr. Seuss'
         version = 1.23
         year    = 2000
    %]
        The cat in the hat sat on the mat.
</pre>
<p>footer:</p>

<pre>        &lt;hr&gt;
        &amp;copy; [% template.year %] [% template.author %]
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>The output generated from the above example is:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;The Cat in the Hat&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
        The cat in the hat sat on the mat.
        &lt;hr&gt;
        &amp;copy; 2000 Dr. Seuss
      &lt;/body&gt;
    &lt;/html&gt;
</pre> <h3>TAGS</h3>
<p>The &quot;TAGS&quot; directive can be used to set the &quot;START_TAG&quot; and &quot;END_TAG&quot; values on a per-template file basis.</p>

<pre>    [% TAGS &lt;+ +&gt; %]
    &lt;+ INCLUDE header +&gt;
</pre>
<p>The TAGS directive may also be used to set a named &quot;TAG_STYLE&quot;</p>

<pre>    [% TAGS html %]
    &lt;!-- INCLUDE header --&gt;
</pre>
<p>See the TAGS and TAG_STYLE configuration options for further details.</p> <h3>DEBUG</h3>
<p>The &quot;DEBUG&quot; directive can be used to enable or disable directive debug messages within a template. The &quot;DEBUG&quot; configuration option must be set to include &quot;DEBUG_DIRS&quot; for the &quot;DEBUG&quot; directives to have any effect. If &quot;DEBUG_DIRS&quot; is not set then the parser will automatically ignore and remove any &quot;DEBUG&quot; directives.</p>
<p>The &quot;DEBUG&quot; directive can be used with an &quot;on&quot; or &quot;off&quot; parameter to enable or disable directive debugging messages from that point forward. When enabled, the output of each directive in the generated output will be prefixed by a comment indicate the file, line and original directive text.</p>

<pre>    [% DEBUG on %]
    directive debugging is on (assuming DEBUG option is set true)
    [% DEBUG off %]
    directive debugging is off
</pre>
<p>The &quot;format&quot; parameter can be used to change the format of the debugging message.</p>

<pre>    [% DEBUG format '&lt;!-- $file line $line : [% $text %] --&gt;' %]
</pre>
