---
title: "HTML::Template::Compiled(3)"
name: "html-template-compiled"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled/"
description: "HTML::Template::Compiled – Template System Compiles HTML::Template files to Perl code"
---

<p>HTML::Template::Compiled – Template System Compiles HTML::Template files to Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::Template::Compiled;
  # recommended options:
  # case_sensitive =&gt; 1
  # search_path_on_include =&gt; 1
  # use_query =&gt; 0
  # default_escape =&gt; 'HTML' # &lt;-- HIGHLY RECOMMENDED
  # note that the following
  # use HTML::Template::Compiled speed =&gt; 1
  # is deprecated (can be problematic under persistent environments)
  # or for the biggest compatibility with HTML::Template
  # case_sensitive =&gt; 0
  # search_path_on_include =&gt; 0
  # use_query =&gt; 1
  # note that the following
  # use HTML::Template::Compiled compatible =&gt; 1;
  # is deprecated (can be problematic under persistent environments)
  # or use HTML::Template::Compiled::Classic
    my $htc = HTML::Template::Compiled-&gt;new(
        filename            =&gt; 'test.tmpl',
        case_sensitive      =&gt; 1,
        default_escape      =&gt; 'HTML',
    );
    $htc-&gt;param(
        BAND =&gt; $name,
        ALBUMS =&gt; [
            { TITLE =&gt; $t1, YEAR =&gt; $y1 },
            { TITLE =&gt; $t2, YEAR =&gt; $y2 },
        ],
    );
    print $htc-&gt;output;
  test.tmpl:
  Band: &lt;TMPL_VAR BAND&gt;
  &lt;TMPL_LOOP ALBUMS&gt;
  Title: &lt;TMPL_VAR TITLE&gt; (&lt;TMPL_VAR YEAR&gt;)
  &lt;/TMPL_LOOP&gt;
  Or use different tag styles:
  Band: &lt;%= BAND %&gt;
  &lt;%loop ALBUMS %&gt;
  Title: &lt;%= TITLE %&gt; (&lt;%= YEAR %&gt;)
  &lt;%/loop %&gt;
  Band: [%= BAND %]
  [%loop ALBUMS %]
  Title: [%= TITLE %] ([%= YEAR %])
  [%/loop %]</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Template::Compiled is a template system which can be used for HTML::Template templates with almost the same API. It offers more flexible template delimiters, additional tags and features, and by compiling the template into perl code it can run significantly faster in persistent environments such as FastCGI or mod_perl.</p>
<p>The goal is to offer more features for flexibility but keep the basic syntax as easy as it is.</p>
<p>Features at a glance:</p>
<dl> 
<dt>Dot notation for objects, hashes and arrays</dt> 
 
<dt>Use expressions without any disadvantages like those in HTML::Template::Expr</dt> 
 
<dt>Write escaping plugins and plugins for new tags</dt> 
 
<dt>Alternate delimiters, e.g. &quot;[%if %]&quot; and &quot;&lt;%if %&gt;&quot;</dt> 
 
<dt>Avoid &quot;global_vars&quot; option by using the &quot;SET_VAR&quot; tag to create aliases.</dt> 
 
<dt>Tags ELSIF, EACH, WHILE, COMMENT, WRAPPER, SWITCH/CASE, INCLUDE_VAR</dt> 
 
<dt>Chomp newlines/whitespace</dt> 

</dl>
<p>For a quick reference, see HTML::Template::Compiled::Reference.</p>
<p>As the basic features work like in HTML::Template, please get familiar with its documentation before.</p>
<p>HTML::Template::Compiled (HTC) does not implement all features of HTML::Template (see &quot;COMPATIBILITY&quot;), and it has got some additional features which are explained below: &quot;ADDITIONAL FEATURES&quot;</p>
<p>See &quot;BENCHMARKS&quot; for some examples on the performance. Since it depends highly on the options used and on the template size there can be no general statement on its performance.</p>
<p>You might want to use HTML::Template::Compiled::Lazy for CGI environments as it doesn't parse the template before calling output. But note that HTC::Lazy isn't much tested, and I don't use it myself, so there's a lack of experience. If you use it and have problems, please report.</p>
<p>HTC will use a lot of memory because it keeps all template objects in memory. If you are on mod_perl, and have a lot of templates, you should preload them at server startup to be sure that it is in shared memory. At the moment HTC is not fully tested for keeping all data in shared memory (e.g. when a copy-on-write occurs), but it seems like it's behaving well. For preloading you can use <br/> HTML::Template::Compiled-&gt;preload($cache_dir).</p>
<p>Generating code, writing it on disk and later <b>eval()</b> it can open security holes, for example if you have more users on the same machine that can access the same files (usually an http server running as 'www' or 'nobody'). See &quot;SECURITY&quot; for details what you can do to safe yourself.</p>
<p>NOTE: If you don't need any of the additional features listed below and if you don't need the speed (in many cases it's probably not worth trading speed for memory), then you might be better off with just using HTML::Template.</p>
<p>NOTE2: If you have any questions, bug reports, send them to me and not to Sam Tregar. This module is developed by me at the moment, independently from HTML::Template, although I try to get most of the tests from it passing for HTC. See &quot;RESOURCES&quot; for current information.</p> <h3>FEATURES FROM HTML::TEMPLATE</h3>
<dl> 
<dt>TMPL_VAR</dt> 
 
<dt>TMPL_LOOP</dt> 
 
<dt>TMPL_(IF|UNLESS|ELSE)</dt> 
 
<dt>TMPL_INCLUDE</dt> 
 
<dt>HTML_TEMPLATE_ROOT</dt> 
 
<dt>ESCAPE=(HTML|URL|JS|0)</dt> 
 
<dt>DEFAULT=...</dt> 
 
<dt>&quot;__first__&quot;, &quot;__last__&quot;, &quot;__inner__&quot;, &quot;__outer__&quot;, &quot;__odd__&quot;, &quot;__counter__&quot;, &quot;__even__&quot;</dt> 
 
<dt>&lt;!-- TMPL_VAR NAME=PARAM1 --&gt;</dt> 
 
<dt>case insensitive var names</dt> 
<dd>use option case_sensitive =&gt; 0 to use this feature (slow down)</dd> 
<dt>filters</dt> 
 
<dt>vars that are subrefs - not implemented, only in HTML::Template::Compiled::Classic</dt> 
 
<dt>scalarref, arrayref, filehandle</dt> 
 
<dt>&quot;global_vars&quot;</dt> 
 
<dt>&quot;query&quot;</dt> 
<dd>Has a bug (doesn't return parameters in included files of included files). I'm working on that.</dd>
</dl> <h3>ADDITIONAL FEATURES</h3>
<p>What can HTC do for you additionally to HTML::Template?</p>
<dl> 
<dt>tag TMPL_ELSIF</dt> 
<dd>No need to have cascading &quot;if-else-if-else&quot;s</dd> 
<dt>tag TMPL_EACH</dt> 
<dd>Iterate over a hash. See &quot;TMPL_EACH&quot;</dd> 
<dt>tag TMPL_WITH</dt> 
<dd>see &quot;TMPL_WITH&quot;</dd> 
<dt>tag TMPL_WHILE</dt> 
<dd>see &quot;TMPL_WHILE&quot;</dd> 
<dt>tag TMPL_SET_VAR</dt> 
<dd>see &quot;SET_VAR&quot;</dd> 
<dt>tag TMPL_USE_VARS</dt> 
<dd>see &quot;USE_VARS&quot;</dd> 
<dt>tags TMPL_COMMENT, TMPL_NOPARSE, TMPL_VERBATIM</dt> 
<dd>see &quot;TMPL_COMMENT&quot;, &quot;TMPL_NOPARSE&quot;, &quot;TMPL_VERBATIM&quot;</dd> 
<dt>tag TMPL_WRAPPER</dt> 
<dd>see &quot;WRAPPER&quot;</dd> 
<dt>&quot;__index__&quot;</dt> 
<dd>Additional loop variable (&quot;__counter__ -1&quot;)</dd> 
<dt>&quot;__break__&quot;</dt> 
<dd>Additional loop variable (see &quot;TMPL_LOOP&quot;)</dd> 
<dt>&quot;__filename__&quot;, &quot;__filenameshort__&quot; (since 0.91_001)</dt> 
<dd>Insert the template filename for debugging:  <pre>    &lt;%= __filename__ %&gt;
    &lt;%= __filenameshort__ %&gt;
    </pre> <p>will turn out as: <br/> templates/path/file.html <br/> path/file.html</p> <p>See also option debug_file in &quot;OPTIONS&quot; for adding the filename globally.</p> </dd> 
<dt>tags TMPL_SWITCH, TMPL_CASE</dt> 
<dd>see &quot;TMPL_SWITCH&quot;</dd> 
<dt>&quot;TMPL_PERL&quot;</dt> 
<dd>Include perl code in your template. See &quot;RUNNING PERL WITH TMPL_PERL&quot;</dd> 
<dt>CHOMP</dt> 
<dd>New in version 0.96_001, please report any bugs and send me suggestions. <p>You can set global chomp options in the constructor. These work like in Template-Toolkit:</p>  <pre>    my $htc = HTML::Template::Compiled-&gt;new(
        pre_chomp  =&gt; 0, # 0, 1, 2, 3, default 0
        post_chomp =&gt; 1, # 0, 1, 2, 3, default 0
    );
    </pre> <p>Meaning of the values: 0: Don't chomp 1: remove only spaces in the line before or after the tag 2: remove all whitespaces before or after the tag, and replace with one space 3: remove all whitespaces before or after the tag</p> <p>In the template you can change that feature by using PRE_CHOMP and POST_CHOMP attributes:</p>  <pre>    &lt;%= foo PRE_CHOMP=3 POST_CHOMP=1 %&gt;
    </pre> <p>The experimental tags +..._chomp have been removed.</p> </dd> 
<dt>Generating perl code</dt> 
<dd>See &quot;IMPLEMENTATION&quot;</dd> 
<dt>better variable access</dt> 
<dd>dot-notation for accessing hash values. See &quot;EXTENDED VARIABLE ACCESS&quot;</dd> 
<dt>rendering objects</dt> 
<dd>dot-notation for accessing object methods. See &quot;RENDERING OBJECTS&quot;</dd> 
<dt>output to filehandle</dt> 
<dd>See &quot;OPTIONS&quot;</dd> 
<dt>Dynamic includes</dt> 
<dd>&quot;INCLUDE_VAR&quot;, &quot;INCLUDE_STRING&quot;. See &quot;INCLUDE&quot;</dd> 
<dt>tag TMPL_IF_DEFINED</dt> 
<dd>Check for definedness instead of truth: <br/> &lt;TMPL_IF_DEFINED NAME=&quot;var&quot;&gt;</dd> 
<dt>ALIAS</dt> 
<dd>Set an alias for a loop variable. You can use the alias then with $alias. The syntax without the &quot;$&quot; is also possible but not recommended any more. <p>For example, these two loops are functionally equivalent:</p>  <pre> &lt;tmpl_loop foo&gt;
   &lt;tmpl_var _&gt;
 &lt;/tmpl_loop foo&gt;
 &lt;tmpl_loop foo alias=current&gt;
   &lt;tmpl_var $current&gt;
 &lt;/tmpl_loop foo&gt;
    </pre> <p>This works with &quot;TMPL_LOOP&quot; and &quot;TMPL_WHILE&quot; at the moment.</p> <p>You can also set aliases with the &quot;SET_VAR&quot; tag. See &quot;SET_VAR&quot;</p> <p>To use template parameters with a &quot;$&quot; at the beginning (which is not officially supported, but some are obviously using it), you can set:</p>  <pre>    local $HTML::Template::Compiled::Compiler::DISABLE_NEW_ALIAS = 1;
    </pre> <p>This is only a temporary workaround and will be removed some day!</p> <p>Note that you are also able to access variables with dollar signs like this:</p>  <pre>    &lt;tmpl_var _.$foo &gt;
    </pre> <p>since underscore means current position in the parameter stash, and aliases are only recognized at the beginning of a template var. But note that dollar signs are still not officially supported.</p> </dd> 
<dt>Chained escaping</dt> 
<dd>See &quot;ESCAPING&quot;</dd> 
<dt>tagstyles</dt> 
<dd>For those who like it (i like it because it is shorter than TMPL_), you can use &lt;% %&gt; tags and the &lt;%= tag instead of &lt;%VAR (which will work, too):  <pre> &lt;%IF blah%&gt;  &lt;%= VARIABLE%&gt;  &lt;%/IF%&gt;
    </pre> <p>Define your own tagstyles and/or deactivate predefined ones. See &quot;OPTIONS&quot; tagstyle.</p> </dd> 
<dt>pre_chomp, post_chomp</dt> 
<dd>See &quot;CHOMP&quot;</dd>
</dl> <h3>MISSING AND DIFFERENT FEATURES</h3>
<p>There are some features of H::T that are missing or behaving different. I'll try to list them here.</p>
<p><i>MISSING FEATURES</i></p>
<dl> 
<dt>die_on_bad_params</dt> 
<dd>I don't think I'll implement that.</dd> 
<dt>force_untaint</dt> 
<dd>Not planned at the moment</dd> 
<dt>vanguard_compatibility_mode</dt> 
<dd>Not planned.</dd> 
<dt>shared_cache, double_cache</dt> 
<dd>Not planned at the moment</dd> 
<dt>blind_cache</dt> 
<dd>Not sure if I should implement. In HTC you have the possibility to set the expire time of the templates (after that time in memory the template file is rechecked if it has changed), so setting a very high value for expire_time would have the same effect as blind_cache. See &quot;CACHING&quot; &quot;expire_time&quot;</dd> 
<dt>double_file_cache</dt> 
<dd>If I understand correctly, in HT, this enables memory and file cache at the same time. In HTC, this is not needed. If you use file_cache and cache, both are used.</dd> 
<dt>file_cache_dir_mode</dt> 
<dd>Not planned. The cache dir must exist, and subdirectories are not created at the moment.</dd> 
<dt>cache_lazy_vars, cache_lazy_loops</dt> 
<dd>Not planned at the moment (This would be for HTML::Template::Compiled::Classic, since it implements code refs).</dd> 
<dt>utf8</dt> 
<dd>Might be added in the future, HTC already has &quot;open_mode&quot;</dd> 
<dt>various debug options</dt> 
<dd>Might be implemented in the future</dd> 
<dt>associate</dt> 
<dd>Not planned.</dd> 
<dt>max_includes</dt> 
<dd>Not planned</dd> 
<dt>die_on_missing_include</dt> 
<dd>Maybe</dd>
</dl>
<p><i>DIFFERENT FEATURES</i></p>
<dl> 
<dt>case_sensitive</dt> 
<dd>default is 1 (on). <p>Deactivate by passing option case_sensitive 0.</p> <p>Note (again): this will slow down templating a lot (50%).</p> <p>Explanation: This has nothing to do with &quot;TMPL_IF&quot; or &quot;tmpl_if&quot;. It's about the variable names. With case_sensitive set to 1, the following tags are different:</p>  <pre>    &lt;tmpl_var Foo&gt; prints the value of hash key 'Foo'
    &lt;tmpl_var fOO&gt; prints the value of hash key 'fOO'
    </pre> <p>With case_sensitive set to 0, all your parameters passed to &quot;param()&quot; are converted to lowercase, and the following tags are the same:</p>  <pre>    &lt;tmpl_var Foo&gt; prints the value of hash key 'foo'
    &lt;tmpl_var fOO&gt; prints the value of hash key 'foo'
    </pre> </dd> 
<dt>subref variables</dt> 
<dd>As of version 0.69, subref variables are not supported any more with HTML::Template::Compiled. Use HTML::Template::Compiled::Classic (contained in this distribution) instead. It provides most features of HTC.</dd> 
<dt>search_path_on_include</dt> 
<dd>Default: 0 <p>In the HTML::Template documentation it says, if search_path_on_include is set to 1, the paths of the path option are searched, while the default behaviour is to look &quot;only&quot; in the current template directory.</p> <p>It's not clear if it still searches in the current directory if set to 1. I found out that it is not, so you cannot have both.</p> <p>In HTML::Template::Compiled, search_path_on_include can have three values: <br/> 0: search current template directory <br/> 1: search paths specified <br/> 2: search paths and current template directory.</p> </dd> 
<dt>open_mode</dt> 
<dd>In HTC you should leave out the &quot;&lt;&quot; at the beginning. <p>If you want to have your templates read in utf-8, use</p>  <pre>    open_mode =&gt; ':encoding(utf-8)',
    </pre> <p>as an option.</p> </dd> 
<dt>use_query</dt> 
<dd>default is 0 (off). Set it via the option &quot;use_query&quot;</dd> 
<dt>Arrayrefs</dt> 
<dd>At the moment this snippet  <pre>  &lt;tmpl_if arrayref&gt;true&lt;tmpl_else&gt;false&lt;/tmpl_if arrayref&gt;
    </pre> <p>with this code:</p>  <pre>    $htc-&gt;param(arrayref =&gt; []);
    </pre> <p>will print true in HTC and false in HTML::Template. In HTML::Template an array is true if it has content, in HTC it's true if it (the reference) is defined. I'll try to find a way to change that behaviour, though that might be for the cost of speed.</p> <p>As of HTML::Template::Compiled 0.85 you can use this syntax:</p>  <pre>    &lt;tmpl_if arrayref# &gt;true&lt;tmpl_else&gt;false&lt;/tmpl_if &gt;
    </pre> <p>In HTML::Template::Compiled::Classic 0.04 it works as in HTML::Template.</p> </dd> 
<dt>debug_cache</dt> 
<dd>Additional to 0 or 1 it can take an array ref for debugging only specific cache operations.</dd>
</dl>
<p>Note: the following is deprecated:</p>

<pre>    To be compatible in all of the above options all use:
 
      use HTML::Template::Compiled compatible =&gt; 1;
 
    If you don't care about these options you should use
 
      use HTML::Template::Compiled speed =&gt; 1;
 which is the default but depending on user wishes that might change.
</pre> <h3>DEPRECATED</h3>
<dl> 
<dt>class methods ExpireTime, EnableSub, CaseSensitive, SearchPathOnInclude, UseQuery</dt> 
 
<dt>option formatter_path</dt> 
 
<dt>tag USE_VARS, not needed anymore</dt> 
 
<dt>option cache_dir (replaced by file_cache_dir)</dt> 
 
<dt>options method_call, deref, default_path, dumper</dt> 
 
<dt>import tags short, compatible, speed</dt> 

</dl> <h3>ESCAPING</h3>
<p>Like in HTML::Template, you have &quot;ESCAPE=HTML&quot;, &quot;ESCAPE=URL&quot; and &quot;ESCAPE_JS&quot;. &quot;ESCAPE=HTML&quot; will only escape '&quot;&amp;&lt;&gt;. If you want to escape more, use &quot;ESCAPE=HTML_ALL&quot;. Additionally you have &quot;ESCAPE=DUMP&quot;, which by default will generate a Data::Dumper output.</p>
<p>You can also chain different escapings, like &quot;ESCAPE=DUMP|HTML&quot;.</p>
<p>Additionally to ESCAPE=JS you have ESCAPE=IJSON which does not escape the single quote.</p> <h3>INCLUDE</h3>
<p>Additionally to</p>

<pre>  &lt;TMPL_INCLUDE NAME=&quot;file.htc&quot;&gt;
</pre>
<p>you can do an include of a template variable:</p>

<pre>  &lt;TMPL_INCLUDE_VAR NAME=&quot;file_include_var&quot;&gt;
  $htc-&gt;param(file_include_var =&gt; &quot;file.htc&quot;);
</pre>
<p>Using &quot;INCLUDE VAR=&quot;...&quot;&quot; is deprecated.</p>
<p>You can also include strings:</p>

<pre>    template:
    inc: &lt;%include_string foo %&gt;
    code:
    $htc-&gt;param(
        foo =&gt; 'included=&lt;%= bar%&gt;',
        bar =&gt; 'real',
    );
    output:
    inc: included=real
</pre>
<p>Note that included strings are not cached and cannot include files or strings themselves.</p> <h3>EXTENDED VARIABLE ACCESS</h3>
<p>With HTC, you have more control over how you access your template parameters. An example:</p>

<pre>  my %hash = (
    SELF =&gt; '/path/to/script.pl',
    LANGUAGE =&gt; 'de',
    BAND =&gt; 'Bauhaus',
    ALBUMS =&gt; [
    {
      NAME =&gt; 'Mask',
      SONGS =&gt; [ { NAME =&gt; 'Hair of the Dog' }, ... ],
    },
    ],
    INFO =&gt; {
      BIOGRAPHY =&gt; '...',
      LINK =&gt; '...'
    },
    NAME =&gt; &quot;Cool script&quot;,
  );
</pre>
<p>Now in the TMPL_LOOP &quot;ALBUMS&quot; you would like to access the path to your script, stored in $hash{SELF}. in HTML::Template you have to set the option &quot;global_vars&quot;, so you can access $hash{SELF} from everywhere. Unfortunately, now &quot;NAME&quot; is also global, which might not a problem in this simple example, but in a more complicated template this is impossible. With HTC, you wouldn't use &quot;global_vars&quot; here, but you can say:</p>

<pre>  &lt;TMPL_VAR .SELF&gt;
</pre>
<p>to access the root element, and you could even say &quot;.INFO.BIOGRAPHY&quot; or &quot;ALBUMS[0].SONGS[0].NAME&quot; (the latter has changed since version 0.79)</p> <h3>RENDERING OBJECTS</h3>
<p>This is still in development, so I might change the API here.</p>
<p>Additionally to feeding a simple hash to HTC, you can feed it objects. To do method calls you can also use '.' in the template.</p>

<pre>  my $htc = HTML::Template::Compiled-&gt;new(
    ...
  );
  $htc-&gt;param(
    VAR =&gt; &quot;blah&quot;,
    OBJECT =&gt; bless({...}, &quot;Your::Class&quot;),
  );
  &lt;TMPL_VAR NAME=&quot;OBJECT.fullname&quot;&gt;
  &lt;TMPL_WITH OBJECT&gt;
  Name: &lt;TMPL_VAR fullname&gt;
  &lt;/TMPL_WITH&gt;
</pre>
<p>&quot;fullname&quot; will call the fullname method of your Your::Class object.</p>
<p>It's recommended to just use the default . value for methods and dereferencing.</p>
<p>I might stop supporting that you can set the values for method calls by setting an option. Ideally I would like to have that behaviour changed only by inheriting.</p> <h3>RUNNING PERL WITH TMPL_PERL</h3>
<p>Yes, templating systems are for separating code and templates. But as it turned out to be implemented much easier than expressions i decided to implement it. But expressions are also available with the option &quot;use_expressions&quot;.</p>
<p>Note: If you have templates that can be edited by untrustworthy persons then you don't want them to include perl code.</p>
<p>So, how do you use the perl-tag? First, you have to set the option &quot;use_perl&quot; to 1 when creating a template object.</p>
<p>Important note: don't use &quot;print&quot; in the included code. Usually the template code is concatenated and returned to your perl script. To 'print' something out use</p>

<pre>    __OUT__ 2**3;
</pre>
<p>This will be turned into something like</p>

<pre>    $OUT .= 2**3;
    # or
    print $fh 2**3;
</pre>
<p>Important note 2: HTC does not parse Perl. if you use the classic tag-delimiters like this:</p>

<pre>    &lt;tmpl_perl if (__CURRENT__-&gt;count &gt; 42) { &gt;
</pre>
<p>this will not work as it might seem. Use other delimiters instead:</p>

<pre>    &lt;%perl if (__CURRENT__-&gt;count &gt; 42) { %&gt;
</pre>
<p>Example:</p>

<pre>    &lt;tmpl_loop list&gt;
    &lt;tmpl_perl unless (__INDEX__ % 3) { &gt;
      &lt;/tr&gt;&lt;tr&gt;
    &lt;tmpl_perl } &gt;
    &lt;/tmpl_loop list&gt;
    # takes the current position of the parameter
    # hash, key 'foo' and multiplies it with 3
    &lt;%perl __OUT__ __CURRENT__-&gt;{foo} * 3; %&gt;
</pre>
<p>List of special keywords inside a perl-tag:</p>
<dl> 
<dt>__OUT__</dt> 
<dd>Is turned into &quot;$OUT .=&quot; or &quot;print $fh&quot;</dd> 
<dt>__HTC__</dt> 
<dd>Is turned into the variable containing the current template object.</dd> 
<dt>__CURRENT__</dt> 
<dd>Turned into the variable containing the current position in the parameter hash.</dd> 
<dt>__ROOT__</dt> 
<dd>Turned into the variable containing the parameter hash.</dd> 
<dt>__INDEX__</dt> 
<dd>Turned into the current index of a loop (starting with 0).</dd>
</dl> <h3>INHERITANCE</h3>
<p>It's possible since version 0.69 to inherit from HTML::Template::Compiled. It's just not documented, and internal method names might change in the near future. I'll try to fix the API and document which methods you can inherit.</p>
<p><i>METHODS TO INHERIT</i></p>
<dl> 
<dt>method_call</dt> 
<dd>Default is &quot;sub method_call { '.' }&quot;</dd> 
<dt>deref</dt> 
<dd>Default is &quot;sub deref { '.' }&quot;</dd> 
<dt>formatter_path</dt> 
<dd>Deprecated, see HTML::Template::Compiled::Formatter please.</dd> 
<dt>compile_early</dt> 
<dd>Define if every included file should be checked and parsed at compile time of the including template or later when it is really used. <p>Default is &quot;sub compile_early { 1 }&quot;</p> </dd> 
<dt>parser_class</dt> 
<dd>Default is &quot;sub parser_class { 'HTML::Template::Compiled::Parser' }&quot; <p>You can write your own parser class (which must inherit from HTML::Template::Compiled::Parser) and use this.</p> <p>HTML::Template::Compiled::Lazy uses this.</p> </dd>
</dl> <h3>DEBUGGING</h3>
<p>For printing out the contents of all the parameters you can do:</p>

<pre>  &lt;TMPL_LOOP ALBUMS&gt;
  Dump: &lt;TMPL_VAR _ ESCAPE=DUMP|HTML&gt;
  &lt;/TMPL_LOOP&gt;
</pre>
<p>The special name &quot;_&quot; gives you the current parameter and &quot;ESCAPE=DUMP&quot; will by default generate a Data::Dumper output of the current variable, in this case it will dump out the contents of every album in a loop. To correctly display that in html &quot;|HTML&quot; will escape html entities.</p> <h3>TMPL_WITH</h3>
<p>If you have a deep leveled hash you might not want to always write THE.FULL.PATH.TO.YOUR.VAR. Jump to your desired level once and then you need only one level. Compare:</p>

<pre>  &lt;TMPL_WITH DEEP.PATH.TO.HASH&gt;
  &lt;TMPL_VAR NAME&gt;: &lt;TMPL_VAR AGE&gt;
  &lt;/TMPL_WITH&gt;
  &lt;TMPL_VAR DEEP.PATH.TO.HASH.NAME&gt;: &lt;TMPL_VAR DEEP.PATH.TO.HASH.AGE&gt;
</pre>
<p>Inside TMPL_WITH you can't reference parent nodes unless you're using global_vars.</p> <h3>TMPL_LOOP</h3>
<p>The special name &quot;_&quot; gives you the current parameter. In loops you can use it like this:</p>

<pre> &lt;tmpl_loop foo&gt;
  Current item: &lt;tmpl_var _ &gt;
 &lt;/tmpl_loop&gt;
</pre>
<p>Also you can give the current item an alias. See &quot;ALIAS&quot;.</p>
<p>The LOOP tag allows you to define a JOIN attribute:</p>

<pre> &lt;tmpl_loop favourite_colors join=&quot;, &quot;&gt;
  &lt;tmpl_var _ &gt;
 &lt;/tmpl_loop&gt;
</pre>
<p>This will output something like &quot;blue, pink, yellow&quot;. This is easier than doing:</p>

<pre> &lt;tmpl_loop favourite_colors&gt;
 &lt;tmpl_unless __first__&gt;, &lt;/tmpl_unless&gt;
  &lt;tmpl_var _ &gt;
 &lt;/tmpl_loop&gt;
</pre>
<p>The &quot;LOOP&quot;, &quot;WHILE&quot; and &quot;EACH&quot; tags allow you to define a BREAK attribute:</p>

<pre> &lt;tmpl_loop bingo break=&quot;3&quot;&gt; &lt;tmpl_var _ &gt;&lt;if __break__&gt;\n&lt;/if&gt;&lt;/tmpl_loop&gt;
    $htc-&gt;param(bingo =&gt; [qw(X 0 _ _ X 0 _ _ X)]);
</pre>
<p>outputs</p>

<pre>    X 0 _
    _ X 0
    _ _ X
</pre>
<p>So specifying BREAK=3 sets __break__ to 1 every 3rd loop iteration.</p>
<p>TMPL_LOOP expects an array reference, also if it is a method call. If you want to iterate with TMPL_LOOP over a list from a method call, set the attribute &quot;context=list&quot;:</p>

<pre>    &lt;tmpl_loop object.list_method context=list&gt;
        &lt;tmpl_var _ &gt;
    &lt;/tmpl_loop&gt;
</pre> <h3>TMPL_WHILE</h3>
<p>Useful for iterating, for example over database resultsets. The directive</p>

<pre>  &lt;tmpl_while resultset.fetchrow&gt;
    &lt;tmpl_var _.0&gt;
  &lt;/tmpl_while&gt;
</pre>
<p>will work like: <br/> while (my $row = $resultset-&gt;fetchrow) { <br/> print $row-&gt;[0]; <br/> }</p>
<p>So the special variable name _ is set to the current item returned by the iterator.</p>
<p>You also can use &quot;ALIAS&quot; here.</p> <h3>TMPL_EACH</h3>
<p>Iterating over a hash. Internally it is not implemented as an each, so you can also sort the output:</p>

<pre>    Sorted alphanumerically by default (since 0.93):
        &lt;tmpl_each letters &gt;
            &lt;tmpl_var __key__ &gt;:&lt;tmpl_var __value__&gt;
        &lt;/tmpl_each letters &gt;
    Sorted numerically:
        &lt;tmpl_each numbers sort=num &gt;
            &lt;tmpl_var __key__ &gt;:&lt;tmpl_var __value__&gt;
        &lt;/tmpl_each numbers &gt;
    Not sorted:
        &lt;tmpl_each numbers sort=0 &gt;
            &lt;tmpl_var __key__ &gt;:&lt;tmpl_var __value__&gt;
        &lt;/tmpl_each numbers &gt;
    Sorted alphanumerically:
        &lt;tmpl_each letters sort=alpha &gt;
            &lt;tmpl_var __key__ &gt;:&lt;tmpl_var __value__&gt;
        &lt;/tmpl_each letters &gt;
</pre>
<p>You have to set the option &quot;loop_context_vars&quot; to true to use the special vars &quot;__key__&quot; and &quot;__value__&quot;.</p>
<p>If you want to iterate over a hash instead of a hashref (some methods might return plain hashes instead of references and TMPL_EACH expects a ref), then you can set &quot;context=list&quot;:</p>

<pre>    &lt;tmpl_each object.hash_method context=list&gt;
    &lt;tmpl_var __key__ &gt;
    &lt;/tmpl_each&gt;
</pre>
<p>Since 1.000_001 you can also define by which variable you want to sort. If you have a hash with hashes as values:</p>

<pre>    $htc-&gt;param(
        letters =&gt; {
            1 =&gt; { letter =&gt;'b' },
            2 =&gt; { letter =&gt;'a' },
            3 =&gt; { letter =&gt;'c' },
        },
    );
    &lt;%each letters sort=alpha sortby=&quot;letter&quot; %&gt;
    &lt;%set_var val value=__value__ %&gt;
    &lt;%= __key__ %&gt; = &lt;%= $val.letter %&gt;
    &lt;%/each%&gt;
</pre> <h3>SET_VAR</h3>
<p>Since 0.96_002</p>
<p>Sets a local variable to the value given in &quot;value&quot; or &quot;expr&quot;</p>

<pre>    &lt;tmpl_set foo expr=23&gt;
    &lt;tmpl_set name=bar expr=23&gt;
    &lt;tmpl_set boo value=var.boo&gt;
    &lt;tmpl_set oof expr=&quot;21*2&quot;&gt;
    &lt;tmpl_var $foo&gt;
    &lt;tmpl_var $bar&gt;
    ...
</pre>
<p>&quot;value=..&quot; behaves like a variable name from the parameter stash. The variable name to set must match /[0-9a-z_]+/i</p>
<p>You can refer to an alias via $alias or simply &quot;alias&quot;. Note that the latter syntax is not recommended any more since it can conflict with parameters from the stash.</p>
<p>If you want to use aliases in includes, you need to use the $alias syntax.</p> <h3>USE_VARS</h3>
<p>deprecated. Was added in 0.96_004 to make it possible to use aliases set with &quot;alias=...&quot; or &quot;SET_VAR&quot; in includes. Now you should rather use the &lt;$alias&gt; syntax.</p>
<p>The following explanation is just there for history and will be removed some time in the future. For now it still works.</p>
<p>Necessary if you want vars like SET_VAR and loop aliases from outside in includes. Before the first use in the include, add:</p>

<pre>    &lt;tmpl_use_vars foo,bar,boo &gt;
</pre>
<p>so that the compiler recognizes them as user defined vars and not parameters from the stash. This statement is valid until the end of the template so you cannot &quot;overwrite&quot; parameters of the stash locally.</p> <h3>WRAPPER</h3>
<p>Since 0.97_005. Experimental. Please test.</p>
<p>Needs option &quot;loop_context_vars&quot;.</p>
<p>Works similar to WRAPPER in Template-Toolkit.</p>
<p>Is similar to TMPL_INCLUDE, just that the included wrapper is wrapped around the content. It can be used to avoid including head and foot separately.</p>

<pre>    &lt;tmpl_wrapper wrapper.html &gt;
    content: some var: &lt;tmpl_var foo &gt;
    &lt;/tmpl_wrapper&gt;
</pre>
<p>In wrapper.html the special loop context var &quot;__wrapper__&quot; is used for the included content:</p>

<pre>    wrapper.html:
    &lt;some&gt;&lt;layout&gt;
    &lt;tmpl_var __wrapped__ &gt;
    &lt;/layout&gt;&lt;/some&gt;
</pre>
<p>Important notes:</p>
<p>If you are using &quot;out_fh&quot; to print directly to a filehandle instead of returning to a string, this feature might not be useful, since it is appending the content inside of the wrapper to a string and prints it when it comes to the end of the wrapper tag. So if you are using &quot;out_fh&quot; to avoid generating long strings in memory, you should rather use TMPL_INCLUDE instead.</p>
<p>Also you need perl 5.8 or higher to use it in combination with out_fh.</p> <h3>TMPL_COMMENT</h3>
<p>For debugging purposes you can temporarily comment out regions:</p>

<pre>  Wanted: &lt;tmpl_var wanted&gt;
    &lt;tmpl_comment outer&gt;
    this won't be printed
      &lt;tmpl_comment inner&gt;
        &lt;tmpl_var unwanted&gt;
      &lt;/tmpl_comment inner&gt;
      &lt;tmpl_var unwanted&gt;
  &lt;/tmpl_comment outer&gt;
  $htc-&gt;param(unwanted =&gt; &quot;no thanks&quot;, wanted =&gt; &quot;we want this&quot;);
</pre>
<p>The output is (whitespaces stripped):</p>

<pre>  Wanted: we want this
</pre>
<p>HTC will ignore anything between COMMENT directives. This is useful for debugging, and also for documentation inside the template which should not be outputted.</p> <h3>TMPL_NOPARSE</h3>
<p>Anything between</p>

<pre>  &lt;tmpl_noparse&gt;...&lt;/tmpl_noparse&gt;
</pre>
<p>will not be recognized as template directives. Same syntax as TMPL_COMMENT. It will output the content, though.</p> <h3>TMPL_VERBATIM</h3>
<p>Anything between</p>

<pre>  &lt;tmpl_verbatim&gt;...&lt;/tmpl_verbatim&gt;
</pre>
<p>will not be recognized as template directives. Same syntax as &quot;TMPL_NOPARSE&quot;, but it will be HTML-Escaped. This can be useful for debugging.</p> <h3>TMPL_SWITCH</h3>
<p>The SWITCH directive has the same syntax as VAR, IF etc. The CASE directive takes a simple string or a comma separated list of strings. Yes, without quotes. This will probably change! I just don't know yet how it should look like. Suggestions?</p>
<p>With that directive you can do simple string comparisons.</p>

<pre> &lt;tmpl_switch language&gt;(or &lt;tmpl_switch name=language&gt;)
  &lt;tmpl_case de&gt;echt cool
  &lt;tmpl_case en&gt;very cool
  &lt;tmpl_case es&gt;superculo
  &lt;tmpl_case fr,se&gt;don't speak french or swedish
  &lt;tmpl_case default&gt;sorry, no translation for cool in language &lt;%=language%&gt; available
  &lt;tmpl_case&gt;(same as default)
 &lt;/tmpl_switch&gt;
</pre>
<p>It's also possible to specify the default with a list of other strings:</p>

<pre> &lt;tmpl_case fr,default&gt;
</pre>
<p>Note that the default case should always be the last statement before the closing switch.</p> <h3>OPTIONS</h3>
<p>As you can cache the generated perl code in files, some of the options are fixed; that means for example if you set the option case_sensitive to 0 and the next time you call the same template with case_sensitive 1 then this will be ignored. The options below will be marked as (fixed).</p>
<dl> 
<dt>path</dt> 
<dd>Path to template files</dd> 
<dt>search_path_on_include</dt> 
<dd>Search the list of paths specified with &quot;path&quot; when including a template. Default is 0 <p>See &quot;DIFFERENT FEATURES&quot; for the additional possible value 2.</p> </dd> 
<dt>file_cache</dt> 
<dd>Set to 1 if you want to use file caching and specify the path with file_cache_dir.</dd> 
<dt>file_cache_dir</dt> 
<dd>Path to caching directory (you have to create it before)</dd> 
<dt>cache_dir</dt> 
<dd>Replaced by file_cache_dir like in HTML::Template. Will be deprecated in future versions.</dd> 
<dt>cache</dt> 
<dd>Is 1 by default. If set to 0, no memory caching is done. Only recommendable if you have a dynamic template content (with scalarref, arrayre for example).</dd> 
<dt>expire_time</dt> 
<dd>Recheck template files on disk after &quot;expire_time&quot; seconds. See &quot;CACHING&quot;</dd> 
<dt>filename</dt> 
<dd>Template to parse</dd> 
<dt>scalarref</dt> 
<dd>Reference to a scalar with your template content. It's possible to cache scalarrefs, too, if you have Digest::MD5 installed. Note that your cache directory might get filled with files from earlier versions. Clean the cache regularly. <p>Don't cache scalarrefs if you have dynamic strings. Your memory might get filled up fast! Use the option</p>  <pre>  cache =&gt; 0
    </pre> <p>to disable memory caching.</p> </dd> 
<dt>arrayref</dt> 
<dd>Reference to array containing lines of the template content (newlines have to be included)</dd> 
<dt>filehandle</dt> 
<dd>Filehandle which contains the template content. Note that HTC will not cache templates created like this.</dd> 
<dt>loop_context_vars (fixed)</dt> 
<dd>Vars like &quot;__first__&quot;, &quot;__last__&quot;, &quot;__inner__&quot;, &quot;__odd__&quot;, &quot;__counter__&quot;, &quot;__index__&quot;, &quot;__outer__&quot;, &quot;__even__&quot; <p>The variable &quot;__index__&quot; works just like &quot;__counter__&quot;, only that it starts at 0 instead of 1.</p> </dd> 
<dt>global_vars (fixed)</dt> 
<dd>If set to 1, every outer variable can be accessed from anywhere in the enclosing scope. <p>Default is 0.</p> <p>Note that I don't recommend using global_vars. For referring to parameters up in the stash you can use aliases via &quot;alias=...&quot; or &quot;SET_VAR&quot;. See &quot;ALIAS&quot; and &quot;SET_VAR&quot;.</p> <p>If you still would like to be able to navigate up the parameter stash, you have the following option:</p> <p>If set to 2, you don't have global vars, but have the possibility to go up the stack one level. Example:</p>  <pre> &lt;tmpl_var ...key&gt;
    </pre> <p>This will get you up 2 levels (remember: one dot means root in HTC) and access the 'key' element.</p> <p>If set to 3 (&quot;3 == 1|2&quot;) you have both, global vars and explicitly going up the stack.</p> <p>So setting global_vars to 2 can save you from global vars but still allows you to browse through the stack.</p> </dd> 
<dt>default_escape</dt> 
<dd> <pre>  my $htc = HTML::Template::Compiled-&gt;new(
    ...
    default_escape =&gt; 'HTML', # or URL
  );
    </pre> <p>Now everything will be escaped for HTML unless you explicitly specify &quot;ESCAPE=0&quot; (no escaping) or &quot;ESCAPE=URL&quot;.</p> </dd> 
<dt>strict (since 0.97_001)</dt> 
<dd>Default: 1 <p>If set to 0 unknown tags will be ignored and output verbatim:</p>  <pre>    &lt;TMPL_FOOBAR anything ... &lt;TMPL_VAR valid&gt;
    </pre> </dd> 
<dt>line_info (fixed) (since 1.000_004)</dt> 
<dd>Default: 0  <pre>  my $htc = HTML::Template::Compiled-&gt;new(
      ...
      line_info =&gt; 1, # default 0
  );
    </pre> <p>If any runtime errors occur, line information will output the template filename and line (instead of &quot;eval&quot; and the generated perl code line)</p> </dd> 
<dt>warnings (fixed) (since 1.000_004)</dt> 
<dd>Default: 0 <p>If set to 1, runtime warnings (like use of uninitialized value) will be output to stderr.</p> <p>If set to 'fatal', any runtime warning will cause the script to die.</p> </dd> 
<dt>no_includes (since 0.92)</dt> 
<dd>Default is 0. If set to 1, the tags INCLUDE, INCLUDE_VAR and INCLUDE_STRING will cause a template syntax error when creating. This can be useful when opening untrusted templates, otherwise any file in the filesystem could be opened.</dd> 
<dt>debug_file (fixed) (since 0.91_001)</dt> 
<dd>Additionally to the context_vars __filename__ and __filenameshort__ you can enable filename debugging globally. <p>If the option is set to 'start', at the start of every template will be added: <br/> &lt;!-- start templates/path/filename.html --&gt;</p> <p>If set to 'end', at the end will be added: <br/> &lt;!-- end templates/path/filename.html --&gt;</p> <p>If set to 'start,end', both comments will be added.</p> <p>If set to 'start,short', 'end,short' or 'start,end,short' the path to the templates will be stripped: <br/> &lt;!-- start path/filename.html --&gt; <br/> &lt;!-- end path/filename.html --&gt;</p> </dd> 
<dt>optimize (fixed) (since 1.001_001)</dt> 
<dd>Hashref with compiler hints. <p>Every access to the parameter stash has to check if the current var is an object or a hash. This allows you to use the same notation for hash accesses and method calls without caring about the data. But this is quite expensive. You can give the compiler hints:</p>  <pre>    HTML::Template::Compiled-&gt;new(
        optimize =&gt; {
            initial_var  =&gt; 1, # defaults
            object_check =&gt; 0,
            root_hash    =&gt; 0,
        },
    </pre> </dd>
</dl> <dl> 
<dt>initial_var</dt> 
<dd>Default: 1 <p>Might become a default in the code itself and removed as an option. Report if you have problems and set it to 0. This is just a minor internal optimization for variable accesses like &quot;[%= foo.bar.baz %]&quot;</p> </dd> 
<dt>object_check</dt> 
<dd>Default: 0 <p>If you are in a loop and make several accesses to the same var, it always checks if it is an object or not:</p>  <pre>    [%loop threads %]
    [%= id %]
    [%= title %]
    [%= ctime %]
    ...
    [%/loop threads %]
    </pre> <p>If you set this to true, the check will be done at the beginning of the loop and saved into a variable, so that subsequent accesses only use the check variable. Same for TMPL_WITH, TMPL_WHILE.</p> <p>If you only have one access in a loop, this might be unnecessary overhead. Also, theoretically, a variable can change during calls.</p> <p>In the most cases this option should be fine. I will set the default to 1 someday probably.</p> </dd> 
<dt>root_hash</dt> 
<dd>It is possible to pass an object to <b>param()</b> instead of a hash. So even every access to the root of the parameter stash has to check if it is an object or a hashref. In the most cases the parameter stash is a hashref. If you are sure that you always have a parameter hash and activate this option, the compiler can avoid this check.</dd>
</dl> 
<dl> 
<dt>objects (fixed) (since 0.91_001)</dt> 
<dd>if set to true, you can use method calls like <br/> &lt;%= object.method %&gt; <p>Default is 'strict' (true). If set to 'strict', the method will be called if we have an object, otherwise it's treated as a hash lookup. If the method doesn't exist, it dies. If set to 'nostrict', the method will be called only if the object 'can' do the method, otherwise it will return undef (this will need Scalar::Util). If set to 0, no method calls are allowed.</p> </dd> 
<dt>deref (fixed)</dt> 
<dd>Deprecated. Please inherit and overwrite method 'deref'. See &quot;INHERITANCE&quot; <p>Define the string you want to use for dereferencing, default is &quot;.&quot; at the moment:</p>  <pre> &lt;TMPL_VAR hash.key&gt;
    </pre> </dd> 
<dt>method_call (fixed)</dt> 
<dd>Deprecated. Please inherit and overwrite method 'method_call'. See &quot;INHERITANCE&quot; <p>Define the string you want to use for method calls, default is . at the moment:</p>  <pre> &lt;TMPL_VAR object.method&gt;
    </pre> <p>Don't use -&gt;, though, like you could in earlier version. Var names can contain: Numbers, letters, '.', '/', '+', '-' and '_', just like HTML::Template. Note that if your var names contain dots, though, they will be treated as hash dereferences. If you want literal dots, use HTML::Template::Compiled::Classic instead.</p> </dd> 
<dt>default_path (fixed)</dt> 
<dd>Deprecated, see HTML::Template::Compiled::Formatter please.  <pre>  my $htc = HTML::Template::Compiled-&gt;new(
    ...
    default_path
         # default is PATH_DEREF
      =&gt; HTML::Template::Compiled::Utils::PATH_FORMATTER,
  );
    </pre> <p>Is needed if you have an unqualified tmpl_var that should be resolved as a call to your formatter, for example. Otherwise you have to call it fully qualified. If your formatter_path is '/', you'd say tmpl_var &quot;_/method&quot;. With the option default_path you can make that the default, so you don't need the &quot;_/&quot;: &quot;tmpl_var method&quot;. If you don't use formatters, don't care about this option.</p> </dd> 
<dt>line_numbers</dt> 
<dd>NOTE: This option does not exist any more; line numbers will always be reported. <p>For debugging: prints the line number of the wrong tag, e.g. if you have a /TMPL_IF that does not have an opening tag.</p> </dd> 
<dt>case_sensitive (fixed)</dt> 
<dd>default is 1, set it to 0 to use this feature like in HTML::Template. Note that this can slow down your program a lot (50%).</dd> 
<dt>dumper</dt> 
<dd>This option is deprecated as of version 0.76. You must now use a plugin instead, like HTML::Template::Compiled::Plugin::DHTML, for example.  <pre>  my $t = HTML::Template::Compiled-&gt;new(
    ...
    dumper = sub { my_cool_dumper($_[0]) },
  );
  ---
  &lt;TMPL_VAR var ESCAPE=DUMP&gt;
    </pre> <p>This will call &quot;my_cool_dumper()&quot; on &quot;var&quot;.</p> <p>Alternatively you can use the DHTML plugin which is using &quot;Data::TreeDumper&quot; and &quot;Data::TreeDumper::Renderer::DHTML&quot;. You'll get a dumper like output which you can collapse and expand, for example. See Data::TreeDumper and Data::TreeDumper::Renderer::DHTML for more information. Example:</p>  <pre>  my $t = HTML::Template::Compiled-&gt;new(
    ...
    dumper = 'DHTML',
  );
    </pre> <p>For an example see &quot;examples/dhtml.html&quot;.</p> </dd> 
<dt>out_fh (fixed)</dt> 
<dd> <pre>  my $t = HTML::Template::Compiled-&gt;new(
    ...
    out_fh =&gt; 1,
  );
  ...
  $t-&gt;output($fh); # or output(\*STDOUT) or even output()
    </pre> <p>This option is fixed, so if you create a template with &quot;out_fh&quot;, every output of this template will print to a specified (or default &quot;STDOUT&quot;) filehandle.</p> </dd> 
<dt>filter</dt> 
<dd>Filter template code before parsing.  <pre>  my $t = HTML::Template::Compiled-&gt;new(
    ...
    filter =&gt; sub { myfilter( ${$_[0]} ) },
    # or
    filter =&gt; [ {
        sub =&gt; sub { myfilter( ${$_[0]} ) },
        format =&gt; 'scalar', # or array
      },
      ...
    ],
  );
    </pre> </dd> 
<dt>tagstyle (fixed)</dt> 
<dd>Specify which styles you want to use. This option takes an arrayref with strings of named tagstyles or your own regexes. <p>At the moment there are the following named tagstyles builtin:</p>  <pre>    # classic (active by default)
    &lt;TMPL_IF foo&gt;&lt;tmpl_var bar&gt;&lt;/TMPL_IF&gt;
    # comment (active by default)
    &lt;!-- TMPL_IF foo --&gt;&lt;!-- TMPL_VAR bar --&gt;&lt;!-- /TMPL_IF --&gt;
    # asp (active by default)
    &lt;%if foo%&gt;&lt;%VAR bar%&gt;&lt;%/if%&gt;
    # php (not active by default)
    &lt;?if foo?&gt;&lt;?var bar?&gt;&lt;?/if foo?&gt;
    # tt (not active by default)
    [%if foo%][%var bar%][%/if foo%]
    </pre> <p>You deactivate a style by saying -stylename. You activate by saying +stylename.</p> <p>Define your own tagstyle by specifying regexes. For example you want to use {&quot;{{if foo}}{{var bar}}{{/if foo}}&quot;, then your definition should be:</p>  <pre>    [
        qr({{), # start of opening tag
        qr(}}), # end of opening tag
        qr({{/), # start of closing tag
        qr(}}), # end of closing tag
    ]
    </pre> <p>NOTE: do not specify capturing parentheses in you regexes. If you need parentheses, use &quot;(?:foo|bar)&quot; instead of &quot;(foo|bar)&quot;.</p> <p>Say you want to deactivate asp-style, comment-style, activate php- and tt-style and your own &quot;{{}} &quot; style, then say:</p>  <pre>    my $htc = HTML::Template::Compiled-&gt;new(
        ...
        tagstyle =&gt; [
            qw(-asp -comment +php +tt),
            [ qr({{), qr(}}), qr({{/), qr(}})],
        ],
    );
    </pre> </dd> 
<dt>use_expressions (since 0.91_003)</dt> 
<dd>Set to 1 if you want to use expressions. The basic expressions work more or less like in HTML::Template::Expr - I took the parsing code from it and used it with some minor changes - thanks to Sam Tregar.  <pre>    &lt;%if expr=&quot;some.var &gt; 3&quot; %&gt;It's grater than 3&lt;%/if %&gt;
    </pre> <p>But with expressions you can also use more complex navigation through the template stash:</p> <p>You can use object methods with parameters. While a normal method call can only be called without parameters, like</p>  <pre>    &lt;%= object.name %&gt;
    </pre> <p>with expressions you can give it parameters:</p>  <pre>    &lt;%= expr=&quot;object.create_link('navi')&quot; %&gt;
    </pre> <p>Inside function and method calls, hash keys you also can use template vars (array indices and hash keys since 0.96_003).</p>  <pre>    &lt;%= expr=&quot;.path.to.hash{var}&quot; %&gt;
    &lt;%= expr=&quot;.path.to.hash{.another.var[123]}{'literal key'}&quot; %&gt;
    </pre> <p>It is only minimally tested yet, so use with care and please report any bugs you find.</p> <p>A useful example: Output a number of items with their prices formatted.</p>  <pre>    my $nf = Number::Format-&gt;new(...);
    my $htc = HTML::Template::Compiled-&gt;new(
        filename =&gt; 'items.html',
        use_expressions =&gt; 1,
    );
    $htc-&gt;param(
        items =&gt; [
            { size =&gt;  50 * 1024 * 1024 * 1024, price =&gt; 49.95 },
            { size =&gt; 250 * 1024 * 1024 * 1024, price =&gt; 110.99 },
        ],
        nf =&gt; $nf,
    );
    </pre> <p>items.html:</p>  <pre>    &lt;%loop .items %&gt;
    Size: &lt;%= expr=&quot;.nf.format_bytes(size)&quot; %&gt;
    Price: &lt;%= expr=&quot;.nf.format_price(price)&quot; %&gt;
    &lt;%/loop %&gt;
    </pre> <p>Output: <br/> Size: 50G <br/> Price: 49,95 EUR</p>  <pre>    Size: 250G
    Price: 110,99 EUR
    </pre> </dd> 
<dt>formatter</dt> 
<dd>Deprecated, see HTML::Template::Compiled::Formatter please. <p>With formatter you can specify how an object should be rendered. This is useful if you don't want object methods to be called, but only a given subset of methods.</p>  <pre>  my $htc = HTML::Template::Compiled-&gt;new(
  ...
  formatter =&gt; {
    'Your::Class' =&gt; {
      fullname =&gt; sub {
        $_[0]-&gt;first . ' ' . $_[0]-&gt;last
      },
      first =&gt; Your::Class-&gt;can('first'),
      last =&gt; Your::Class-&gt;can('last'),
      },
    },
  );
  # $obj is a Your::Class object
  $htc-&gt;param(obj =&gt; $obj);
  # Template:
  # Fullname: &lt;tmpl_var obj/fullname&gt;
    </pre> </dd> 
<dt>formatter_path (fixed)</dt> 
<dd>Deprecated, see HTML::Template::Compiled::Formatter please.</dd> 
<dt>debug</dt> 
<dd>If set to 1 you will get the generated perl code on standard error</dd> 
<dt>use_query</dt> 
<dd>Set it to 1 if you plan to use the <b>query()</b> method. Default is 0. <p>Explanation: If you want to use <b>query()</b> to collect information on the template HTC has to do extra-work while compiling and uses extra-memory, so you can choose to save HTC work by setting use_query to 0 (default) or letting HTC do the extra work by setting it to 1. If you would like 1 to be the default, write me. If enough people write me, I'll think about it =)</p> </dd> 
<dt>use_perl</dt> 
<dd>Set to 1 if you want to use the perl-tag. See &quot;TMPL_PERL&quot;. Default is 0.</dd> 
<dt>cache_debug</dt> 
<dd>Default: 0 <p>You can debug hits and misses for file cache and memory cache:</p>  <pre>    # debug all cache
    my $htc = HTML::Template::Compiled-&gt;new(
        cache_debug =&gt; 1,
        ...
    );
    # only debug misses
    my $htc = HTML::Template::Compiled-&gt;new(
        cache_debug =&gt; [qw/ file_miss mem_miss /],
        ...
    );
    </pre> <p>Possible values when passing an array ref: file_miss file_hit mem_miss mem_hit</p> <p>Output looks similar to HTML::Template cache_debug and will be output to STDERR via <b>warn()</b>.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>clear_cache ([DIR])</dt> 
<dd>Class method. It will clear the memory cache either of a specified cache directory:  <pre>  HTML::Template::Compiled-&gt;clear_cache($cache_dir);
    </pre> <p>or all memory caches:</p>  <pre>  HTML::Template::Compiled-&gt;clear_cache();
    </pre> </dd> 
<dt>clear_filecache</dt> 
<dd>Class- or object-method. Removes all generated perl files from a given directory.  <pre>  # clear a directory
  HTML::Template::Compiled-&gt;clear_filecache('cache_directory');
  # clear this template's cache directory (and not one template file only!)
  $htc-&gt;clear_filecache();
    </pre> </dd> 
<dt>param</dt> 
<dd>Works like in HTML::Template.</dd> 
<dt>query</dt> 
<dd>Works like in HTML::Template. But it is not activated by default. If you want to use it, specify the use_query option.</dd> 
<dt>preload</dt> 
<dd>Class method. Will preload all template files from a given cachedir into memory. Should be done, for example in a mod_perl environment, at server startup, so all templates go into &quot;shared memory&quot;  <pre>  HTML::Template::Compiled-&gt;preload($cache_dir);
    </pre> <p>If you don't do preloading in mod_perl, memory usage might go up if you have a lot of templates.</p> <p>Note: the directory is *not* the template directory. It should be the directory which you give as the file_cache_dir option.</p> </dd> 
<dt>precompile</dt> 
<dd>Class method. It will precompile a list of template files into the specified cache directory. See &quot;PRECOMPILE&quot;.</dd> 
<dt>clear_params</dt> 
<dd>Empty all parameters.</dd> 
<dt>debug_code (since 0.91_003)</dt> 
<dd>If you get an error from the generated template, you might want to debug the executed code. You can now call &quot;debug_code&quot; to get the compiled code and the line the error occurred. Note that the reported line might not be the exact line where the error occurred, also look around the line. The template filename reported does currently only report the main template, not the name of an included template. I'll try to fix that.  <pre>    local $HTML::Template::Compiled::DEBUG = 1;
    my $htc = HTML::Template::Compiled-&gt;new(
        filename =&gt; 'some_file_with_runtime_error.html',
    );
    eval {
        print $htc-&gt;output;
    };
    if ($@) {
        # reports as text
        my $msg = $htc-&gt;debug_code;
        # reports as a html table
        my $msg_html = $htc-&gt;debug_code('html');
    }
    </pre> </dd> 
<dt>get_plugin</dt> 
<dd> <pre>    my $plugin = $htc-&gt;get_plugin('Name::of::plugin');
    </pre> <p>Returns the plugin object of that classname. If the plugin is only a string (the classname itself), it returns this string, so this method is only useful for plugin objects.</p> </dd> 
<dt>var2expression</dt> 
<dd>Useful for plugins. Parses a template var (&quot;name=&quot;foo.bar.baz&quot;&quot; and returns the perl expression for the compiler.</dd>
</dl> <h2>EXPORT</h2>
<p>None.</p> <h2>CACHING</h2>
<p>You create a template almost like in HTML::Template:</p>

<pre>  my $t = HTML::Template::Compiled-&gt;new(
    path                =&gt; 'templates',
    loop_context_vars   =&gt; 1,
    filename            =&gt; 'test.html',
    # for testing without cache comment out
    file_cache          =&gt; 1,
    file_cache_dir      =&gt; &quot;cache&quot;,
  );
</pre>
<p>The next time you start your application and create a new template, HTC will read all generated perl files, and a call to the constructor like above won't parse the template, but just use the loaded code. If your template file has changed, though, then it will be parsed again.</p>
<p>You can set the expire time of a template by passing the option</p>

<pre>    expire_time =&gt; $seconds
</pre>
<p>Note that</p>

<pre>    HTML::Template::Compiled-&gt;ExpireTime($seconds);
    C&lt;$HTML::Template::Compiled::NEW_CHECK&gt;
</pre>
<p>are deprecated since they change a global variable which is then visible in the whole process, so in persistent environments other apps might be affected.</p>
<p>So an expire time of 600 seconds (default) will check after 10 minutes if the tmpl file was modified. Set it to a very high value will then ignore any changes, until you delete the generated code. For development you should set it to 0, for a pre-production server you can set it to 60 seconds, for example. It can make quite a difference.</p> <h2>PLUGINS</h2>
<p>At the moment you can use and write plugins for the &quot;ESCAPE&quot; attribute. See HTML::Template::Compiled::Plugin::XMLEscape for an example how to use it; and have a look at the source code if you want to know how to write a plugin yourself.</p>
<p>Using Plugins:</p>

<pre>    my $htc = HTML::Template::Compiled-&gt;new(
        ...
        plugin =&gt; ['HTML::Template::Compiled::Foo::Bar'],
        # oor shorter:
        plugin =&gt; ['::Foo::Bar'],
    );
</pre> <h2>LAZY LOADING</h2>
<p>Let's say you're in a CGI environment and have a lot of includes in your template, but only few of them are actually used. HTML::Template::Compiled will (as HTML::Template does) parse all of your includes at once. Just like the &quot;use&quot; function does in perl. To get a behaviour like require, use HTML::Template::Compiled::Lazy.</p> <h2>TODO</h2>
<p>associate, methods with simple parameters, expressions, pluggable, ...</p> <h2>IMPLEMENTATION</h2>
<p>HTC generates a perl subroutine out of every template. Each included template is a subroutine for itself. You can look at the generated code by activating file caching and looking into the cache directory. When you call &quot;output()&quot;, the subroutine is called. The subroutine either creates a string and adds each template text or the results of the tags to the string, or it prints it directly to a filehandle. Because of the implementation you have to know at creation time of the module if you want to get a string back or if you want to print to a filehandle.</p> <h2>SECURITY</h2>
<p>HTML::Template::Compiled uses basically the same file caching model as, for example, Template- Toolkit does: The compiled Perl code is written to disk and later reread via &quot;do&quot; or by reading the file and &quot;eval&quot; the content.</p>
<p>If you are sharing a read/write environment with untrusted users (for example on a machine with a webserver, like many webhosters offer, and all scripts are running as the same httpd user), realize that there is possibility of modifying the Perl code that is cached and then executed. The best solution is to not be in such an environment!</p>
<p>In this case it is the safest option to generate your compiled templates on a local machine and just put the compiled templates onto the server, with no write access for the http server. Set the &quot;expire_time&quot; option to a high value so that HTC never attempts to check the template timestamp to force a regenerating of the code.</p>
<p>If you are alone on the machine, but you are running under taint mode (see perlsec) then you have to explicitly set the $UNTAINT variable to 1. HTC will then untaint the code for you and treat it as if it were safe (it hopefully is =).</p> <h2>PRECOMPILE</h2>
<p>I think there is no way to provide an easy function for precompiling, because every template can have different options. If you have all your templates with the same options, then you can use the precompile class method. It works like this:</p>

<pre>  HTML::Template::Compiled-&gt;precompile(
    # usual options like path, default_escape, global_vars, file_cache_dir, ...
    filenames =&gt; [ list of template-filenames ],
  );
</pre>
<p>This will then pre-compile all templates into file_cache_dir. Now you would just put this directory onto the server, and it doesn't need any write-permissions, as it will be never changed (until you update it because templates have changed).</p> <h2>BENCHMARKS</h2>
<p>The options &quot;case_sensitive&quot;, &quot;loop_context_vars&quot; and &quot;global_vars&quot; can have the biggest influence on speed.</p>
<p>Setting case_sensitive to 1, loop_context_vars to 0 and global_vars to 0 saves time.</p>
<p>On the other hand, compared to HTML::Template, you have a large speed gain under mod_perl if you use case_sensitive = 1, loop_context_vars = 0, With CGI HTC is slower.</p>
<p>See the &quot;examples/bench.pl&quot; contained in this distribution.</p>
<p>Here are some examples from the benchmark script. I'm showing only Template::AutoFilter, Template::HTML, HTML::Template and HTC. These four modules allow you to set automatic HTML escaping ('filter') for all variables.</p>

<pre> loop_context_vars 1
 global_vars 0
 case_sensitive 1
 default_escape HTML (respectively Template::AutoFilter and Template::HTML)
 ht: HTML::Template 2.10
 htc: HTML::Template::Compiled 0.95
 ttaf: Template::AutoFilter 0.112350 with Template 2.22
 tth: Template::HTML 0.02 with Template 2.22
</pre>
<p>First test is with the test.(htc|tt) from the examples directory, about 900 bytes.</p>
<p>Test without file cache and without memory cache.</p>

<pre>              all_ht:  1 wallclock secs ( 0.40 usr +  0.00 sys =  0.40 CPU) @ 250.00/s (n=100)
             all_htc:  1 wallclock secs ( 1.74 usr +  0.01 sys =  1.75 CPU) @ 57.14/s (n=100)
 all_ttaf_new_object:  1 wallclock secs ( 1.69 usr +  0.01 sys =  1.70 CPU) @ 58.82/s (n=100)
  all_tth_new_object:  1 wallclock secs ( 1.44 usr +  0.00 sys =  1.44 CPU) @ 69.44/s (n=100)
</pre>
<p>With file cache:</p>

<pre>              all_ht:  1 wallclock secs ( 1.03 usr +  0.01 sys =  1.04 CPU) @ 379.81/s (n=395)
             all_htc:  1 wallclock secs ( 1.07 usr +  0.00 sys =  1.07 CPU) @ 260.75/s (n=279)
 all_ttaf_new_object:  1 wallclock secs ( 1.07 usr +  0.04 sys =  1.11 CPU) @ 251.35/s (n=279)
  all_tth_new_object:  1 wallclock secs ( 1.01 usr +  0.04 sys =  1.05 CPU) @ 227.62/s (n=239)
</pre>
<p>With memory cache:</p>

<pre>       all_ht:  1 wallclock secs ( 1.04 usr +  0.00 sys =  1.04 CPU) @ 461.54/s (n=480)
      all_htc:  1 wallclock secs ( 1.05 usr +  0.01 sys =  1.06 CPU) @ 3168.87/s (n=3359)
 process_ttaf:  1 wallclock secs ( 1.04 usr +  0.00 sys =  1.04 CPU) @ 679.81/s (n=707)
  process_tth:  1 wallclock secs ( 1.05 usr +  0.00 sys =  1.05 CPU) @ 609.52/s (n=640)
</pre>
<p>Now I'm using a template with about 18Kb by multiplying the example template 20 times. You can see that everything is running slower but some run more slower than others.</p>
<p>Test without file cache and without memory cache.</p>

<pre>              all_ht:  8 wallclock secs ( 7.57 usr +  0.04 sys =  7.61 CPU) @ 13.14/s (n=100)
             all_htc: 32 wallclock secs (32.08 usr +  0.06 sys = 32.14 CPU) @  3.11/s (n=100)
 all_ttaf_new_object: 36 wallclock secs (36.21 usr +  0.04 sys = 36.25 CPU) @  2.76/s (n=100)
  all_tth_new_object: 29 wallclock secs (28.92 usr +  0.05 sys = 28.97 CPU) @  3.45/s (n=100)
</pre>
<p>With file cache:</p>

<pre>              all_ht:  8 wallclock secs ( 7.22 usr +  0.00 sys =  7.22 CPU) @ 13.85/s (n=100)
             all_htc:  5 wallclock secs ( 5.32 usr +  0.00 sys =  5.32 CPU) @ 18.80/s (n=100)
 all_ttaf_new_object:  8 wallclock secs ( 7.59 usr +  0.15 sys =  7.74 CPU) @ 12.92/s (n=100)
  all_tth_new_object:  9 wallclock secs ( 8.74 usr +  0.19 sys =  8.93 CPU) @ 11.20/s (n=100)
</pre>
<p>With memory cache:</p>

<pre>       all_ht:  1 wallclock secs ( 1.04 usr +  0.01 sys =  1.05 CPU) @ 15.24/s (n=16)
      all_htc:  1 wallclock secs ( 1.12 usr +  0.00 sys =  1.12 CPU) @ 272.32/s (n=305)
 process_ttaf:  1 wallclock secs ( 1.07 usr +  0.00 sys =  1.07 CPU) @ 39.25/s (n=42)
  process_tth:  1 wallclock secs ( 1.05 usr +  0.00 sys =  1.05 CPU) @ 34.29/s (n=36)
</pre>
<p>So the performance difference highly depends on the size of the template and on the various options. You can see that using the 900byte template HTC is slower with file cache than HTML::Template, but with the 18Kb template it's faster.</p> <h2>EXAMPLES</h2>
<p>See &quot;objects.html&quot; in examples (and &quot;examples/objects.pl&quot;) for an example how to feed objects to HTC.</p> <h2>BUGS</h2>
<p>Probably many bugs I don't know yet =)</p>
<p>Use the bugtracking system to report a bug: http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-Template-Compiled</p> <h2>Why another Template System?</h2>
<p>You might ask why I implement yet another templating system. There are so many to choose from. Well, there are several reasons.</p>
<p>I like the syntax of HTML::Template *because* it is very restricted. It's also easy to use (template syntax and API). However, there are some things I miss I try to implement here.</p>
<p>I think while HTML::Template is quite good, the implementation can be made more efficient (and still pure Perl). That's what I'm trying to achieve.</p>
<p>I use it in my web applications, so I first write it for myself =) If I can efficiently use it, it was worth it.</p> <h2>RESOURCES</h2>
<p>See http://htcompiled.sf.net/ for svn access.</p> <h2>SEE ALSO</h2>
<p>HTML::Template</p>
<p>HTML::Template::JIT</p>
<p>Template - Toolkit</p>
<p>http://www.tinita.de/projects/perl/</p> <h2>AUTHOR</h2>
<p>Tina Mueller</p> <h2>CREDITS</h2>
<p>Sam Tregar big thanks for ideas and letting me use his HTML::Template test suite</p>
<p>Bjoern Kriews for original idea and contributions</p>
<p>Special Thanks to Sascha Kiefer - he finds all the bugs!</p>
<p>Ronnie Neumann, Martin Fabiani, Kai Sengpiel, Jan Willamowius, Justin Day, Steffen Winkler, Henrik Tougaard for ideas, beta-testing and patches</p>
<p>&lt;http://www.perlmonks.org/&gt; and http://www.perl-community.de/&gt; for everyday learning</p>
<p>Corion, Limbic~Region, tye, runrig and others from perlmonks.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2012 by Tina Mueller</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
