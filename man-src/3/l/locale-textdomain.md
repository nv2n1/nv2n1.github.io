---
title: "Locale::TextDomain(3)"
name: "locale-textdomain"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-textdomain/"
description: "Locale::TextDomain – Perl Interface to Uniforum Message Translation"
---

<p>Locale::TextDomain – Perl Interface to Uniforum Message Translation</p> <h2>SYNOPSIS</h2>
<pre><code> use Locale::TextDomain ('my-package', @locale_dirs);
 
 use Locale::TextDomain qw (my-package);
 
 my $translated = __"Hello World!\n";
 
 my $alt = $__{"Hello World!\n"};
 
 my $alt2 = $__-&gt;{"Hello World!\n"};
 my @list = (N__"Hello",
             N__"World");
 
 printf (__n ("one file read", 
              "%d files read", 
              $num_files),
         $num_files);
 print __nx ("one file read", "{num} files read", $num_files,
             num =&gt; $num_files);
 my $translated_context = __p ("Verb, to view", "View");
 printf (__np ("Files read from filesystems",
               "one file read", 
               "%d files read", 
               $num_files),
         $num_files);
 print __npx ("Files read from filesystems",
              "one file read", 
              "{num} files read", 
              $num_files,
              num =&gt; $num_files);</code></pre><h2>DESCRIPTION</h2>
<p>The module <b>Locale::TextDomain</b>(3pm) provides a high-level interface to Perl message translation.</p> <h3>Textdomains</h3>
<p>When you request a translation for a given string, the system used in libintl-perl follows a standard strategy to find a suitable message catalog containing the translation: Unless you explicitly define a name for the message catalog, libintl-perl will assume that your catalog is called 'messages' (unless you have changed the default value to something else via <b>Locale::Messages</b>(3pm), method <b>textdomain()</b>).</p>
<p>You might think that his default strategy leaves room for optimization and you are right. It would be a lot smarter if multiple software packages, all with their individual message catalogs, could be installed on one system, and it should also be possible that third-party components of your software (like Perl modules) can load their message catalogs, too, without interfering with yours.</p>
<p>The solution is clear, you have to assign a unique name to your message database, and you have to specify that name at run-time. That unique name is the so-called <i>textdomain</i> of your software package. The name is actually arbitrary but you should follow these best-practice guidelines to ensure maximum interoperability:</p>
<dl> 
<dt>File System Safety</dt> 
<dd>In practice, textdomains get mapped into file names, and you should therefore make sure that the textdomain you choose is a valid filename on every system that will run your software.</dd> 
<dt>Case-sensitivity</dt> 
<dd>Textdomains are always case-sensitive (i. e. 'Package' and 'PACKAGE' are not the same). However, since the message catalogs will be stored on file systems, that may or may not distinguish case when looking up file names, you should avoid potential conflicts here.</dd> 
<dt>Textdomain Should Match CPAN Name</dt> 
<dd>If your software is listed as a module on CPAN, you should simply choose the name on CPAN as your textdomain. The textdomain for libintl-perl is hence 'libintl-perl'. But please replace all periods ('.') in your package name with an underscore because ...</dd> 
<dt>Internet Domain Names as a Fallback</dt> 
<dd>... if your software is <i>not</i> a module listed on CPAN, as a last resort you should use the Java(tm) package scheme, i. e. choose an internet domain that you are owner of (or ask the owner of an internet domain) and concatenate your preferred textdomain with the reversed internet domain. Example: Your company runs the web-site 'www.foobar.org' and is the owner of the domain 'foobar.org'. The textdomain for your company's software 'barfoos' should hence be 'org.foobar.barfoos'.</dd>
</dl>
<p>If your software is likely to be installed in different versions on the same system, it is probably a good idea to append some version information to your textdomain.</p>
<p>Other systems are less strict with the naming scheme for textdomains but the phenomena known as Perl is actually a plethora of small, specialized modules and it is probably wisest to postulate some namespace model in order to avoid chaos.</p> <h3>Binding textdomains to directories</h3>
<p>Once the system knows the <i>textdomain</i> of the message that you want to get translated into the user's language, it still has to find the correct message catalog. By default, libintl-perl will look up the string in the translation database found in the directories <i>/usr/share/locale</i> and <i>/usr/local/share/locale</i> (in that order).</p>
<p>It is neither guaranteed that these directories exist on the target machine, nor can you be sure that the installation routine has write access to these locations. You can therefore instruct libintl-perl to search other directories prior to the default directories. Specifying a different search directory is called <i>binding</i> a textdomain to a directory.</p>
<p>Beginning with version 1.20, <b>Locale::TextDomain</b> extends the default strategy by a Perl-specific approach. If File::ShareDir is installed, it will look in the subdirectories named <i>locale</i> and <i>LocaleData</i> (in that order) in the directory returned by &quot;File::ShareDir::dist_dir ($textdomain)&quot; (if File::ShareDir is installed), and check for a database containing the message for your textdomain there. This allows you to install your database in the Perl-specific shared directory using Module::Install's &quot;install_share&quot; directive or the Dist::Zilla ShareDir plugin.</p>
<p>If File::ShareDir is not available, or if Locale::TextDomain fails to find the translation files in the File::ShareDir directory, it will next look in every directory found in the standard include path @INC, and check for a database containing the message for your textdomain there. Example: If the path <i>/usr/lib/perl/5.8.0/site_perl</i> is in your @INC, you can install your translation files in <i>/usr/lib/perl/5.8.0/site_perl/LocaleData</i>, and they will be found at run-time.</p> <h2>USAGE</h2>
<p>It is crucial to remember that you use <b>Locale::TextDomain</b>(3) as specified in the section &quot;SYNOPSIS&quot;, that means you have to <b>use</b> it, not <b>require</b> it. The module behaves quite differently compared to other modules.</p>
<p>The most significant difference is the meaning of the list passed as an argument to the <b>use()</b> function. It actually works like this:</p>

<pre>    use Locale::TextDomain (TEXTDOMAIN, DIRECTORY, ...)
</pre>
<p>The first argument (the first string passed to <b>use()</b>) is the textdomain of your package, optionally followed by a list of directories to search <i>instead</i> of the Perl-specific directories (see above: <i>/LocaleData</i> appended to a <i>File::ShareDir</i> directory and every path in @INC).</p>
<p>If you are the author of a package 'barfoos', you will probably put the line</p>

<pre>    use Locale::TextDomain 'barfoos';
</pre>
<p>resp. for non-CPAN modules</p>

<pre>    use Locale::TextDomain 'org.foobar.barfoos';
</pre>
<p>in every module of your package that contains translatable strings. If your module has been installed properly, including the message catalogs, it will then be able to retrieve these translations at run-time.</p>
<p>If you have not installed the translation database in a directory <i>LocaleData</i> in the File::ShareDir directory or the standard include path @INC (or in the system directories <i>/usr/share/locale</i> resp. <i>/usr/local/share/locale</i>), you have to explicitly specify a search path by giving the names of directories (as strings!) as additional arguments to <b>use()</b>:</p>

<pre>    use Locale::TextDomain qw (barfoos ./dir1 ./dir2);
</pre>
<p>Alternatively you can call the function <b>bindtextdomain()</b> with suitable arguments (see the entry for <b>bindtextdomain()</b> in &quot;FUNCTIONS&quot; in Locale::Messages). If you do so, you should pass &quot;undef&quot; as an additional argument in order to avoid unnecessary lookups:</p>

<pre>    use Locale::TextDomain ('barfoos', undef);
</pre>
<p>You see that the arguments given to <b>use()</b> have nothing to do with what is imported into your namespace, but they are rather arguments to <b>textdomain()</b>, resp. <b>bindtextdomain()</b>. Does that mean that <b>Locale::TextDomain</b> exports nothing into your namespace? Umh, not exactly ... in fact it imports <i>all</i> functions listed below into your namespace, and hence you should not define conflicting functions (and variables) yourself.</p>
<p>So, why has Locale::TextDomain to be different from other modules? If you have ever written software in C and prepared it for internationalization (i18n), you will probably have defined some preprocessor macros like:</p>

<pre>    #define _(String) dgettext (&quot;my-textdomain&quot;, String)
    #define N_(String) String
</pre>
<p>You only have to define that once in C, and the textdomain for your package is automatically inserted into all gettext functions. In Perl there is no such mechanism (at least it is not portable, option -P) and using the gettext functions could become quite cumbersome without some extra fiddling:</p>

<pre>    print dgettext (&quot;my-textdomain&quot;, &quot;Hello world!\n&quot;);
</pre>
<p>This is no fun. In C it would merely be a</p>

<pre>    printf (_(&quot;Hello world!\n&quot;));
</pre>
<p>Perl has to be more concise and shorter than C ... see the next section for how you can use <b>Locale::TextDomain</b> to end up in Perl with a mere</p>

<pre>    print __&quot;Hello World!\n&quot;;
</pre> <h2>EXPORTED FUNCTIONS</h2>
<p>All functions have quite funny names on purpose. In fact the purpose for that is quite clear: They should be short, operator-like, and they should not yell for conflicts with existing functions in <i>your</i> namespace. You will understand it, when you internationalize your first Perl program or module. Preparing it is more like marking strings as being translatable than inserting function calls. Here we go:</p>
<dl> 
<dt><b>__ MSGID</b></dt> 
<dd><b>NOTE:</b> This is a <i>double</i> underscore! <p>The basic and most-used function. It is a short-cut for a call to <b>gettext()</b> resp. <b>dgettext()</b>, and simply returns the translation for <b>MSGID</b>. If your old code reads like this:</p>  <pre>    print &quot;permission denied&quot;;
    </pre> <p>You will now write:</p>  <pre>    print __&quot;permission denied&quot;;
    </pre> <p>That's all, the string will be output in the user's preferred language, provided that you have installed a translation for it.</p> <p>Of course you can also use parentheses:</p>  <pre>    print __(&quot;permission denied&quot;);
    </pre> <p>Or even:</p>  <pre>    print (__(&quot;permission denied&quot;));
    </pre> <p>In my eyes, the first version without parentheses looks best.</p> </dd> 
<dt><b>__x MSGID, ID1 =&gt; VAL1, ID2 =&gt; VAL2, ...</b></dt> 
<dd>One of the nicest features in Perl is its capability to interpolate variables into strings:  <pre>    print &quot;This is the $color $thing.\n&quot;;
    </pre> <p>This nice feature might con you into thinking that you could now write</p>  <pre>    print __&quot;This is the $color $thing.\n&quot;;
    </pre> <p>Alas, that would be nice, but it is not possible. Remember that the function __() serves both as an operator for translating strings <i>and</i> as a mark for translatable strings. If the above string would get extracted from your Perl code, the un-interpolated form would end up in the message catalog because when parsing your code it is unpredictable what values the variables $thing and $color will have at run-time (this fact is most probably one of the reasons you have written your program for).</p> <p>However, at run-time, Perl will have interpolated the values already <i>before</i> __() (resp. the underlying <b>gettext()</b> function) has seen the original string. Consequently something like &quot;This is the red car.\n&quot; will be looked up in the message catalog, it will not be found (because only &quot;This is the $color $thing.\n&quot; is included in the database), and the original, untranslated string will be returned. Honestly, because this is almost always an error, the <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1) program will bail out with a fatal error when it comes across that string in your code.</p> <p>There are two workarounds for that:</p>  <pre>    printf __&quot;This is the %s %s.\n&quot;, $color, $thing;
    </pre> <p>But that has several disadvantages: Your translator will only see the isolated string, and without the surrounding code it is almost impossible to interpret it correctly. Of course, GNU emacs and other software capable of editing PO translation files will allow you to examine the context in the source code, but it is more likely that your translator will look for a less challenging translation project when she frequently comes across such messages.</p> <p>And even if she does understand the underlying programming, what if she has to reorder the color and the thing like in French:</p>  <pre>    msgid &quot;This is the red car.\n&quot;;
    msgstr &quot;Cela est la voiture rouge.\n&quot;
    </pre> <p>Zut alors! While it is possible to reorder the arguments to <b>printf()</b> and friends, it requires a syntax that is is nothing that you want to learn.</p> <p>So what? The Perl backend to GNU gettext has defined an alternative format for interpolatable strings:</p>  <pre>    &quot;This is the {color} {thing}.\n&quot;;
    </pre> <p>Instead of Perl variables you use place-holders (legal Perl variables are also legal place-holders) in curly braces, and then you call</p>  <pre>    print __x (&quot;This is the {color} {thing}.\n&quot;, 
               thing =&gt; $thang,
               color =&gt; $color);
    </pre> <p>The function _<b>_x()</b> will take the additional hash and replace all occurencies of the hash keys in curly braces with the corresponding values. Simple, readable, understandable to translators, what else would you want? And if the translator forgets, misspells or otherwise messes up some &quot;variables&quot;, the <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1) program, that is used to compile the textual translation file into its binary representation will even choke on these errors and refuse to compile the translation.</p> </dd> 
<dt><b>__n MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>Whew! That looks complicated ... It is best explained with an example. We'll have another look at your vintage code:  <pre>    if ($files_deleted &gt; 1) {
        print &quot;All files have been deleted.\n&quot;;
    } else {
        print &quot;One file has been deleted.\n&quot;;
    }
    </pre> <p>Your intent is clear, you wanted to avoid the cumbersome &quot;1 files deleted&quot;. This is okay for English, but other languages have more than one plural form. For example in Russian it makes a difference whether you want to say 1 file, 3 files or 6 files. You will use three different forms of the noun 'file' in each case. [Note: Yep, very smart you are, the Russian word for 'file' is in fact the English word, and it is an invariable noun, but if you know that, you will also understand the rest despite this little simplification ...].</p> <p>That is the reason for the existence of the function <b>ngettext()</b>, that _<b>_n()</b> is a short-cut for:</p>  <pre>    print __n&quot;One file has been deleted.\n&quot;, 
             &quot;All files have been deleted.\n&quot;,
             $files_deleted;
    </pre> <p>Alternatively:</p>  <pre>    print __n (&quot;One file has been deleted.\n&quot;,
               &quot;All files have been deleted.\n&quot;,
               $files_deleted);
    </pre> <p>The effect is always the same: libintl-perl will find out which plural form to pick for your user's language, and the output string will always look okay.</p> </dd> 
<dt><b>__nx MSGID, MSGID_PLURAL, COUNT, VAR1 =&gt; VAL1, VAR2 =&gt; VAL2, ...</b></dt> 
<dd>Bringing it all together:  <pre>    print __nx (&quot;One file has been deleted.\n&quot;,
                &quot;{count} files have been deleted.\n&quot;,
                $num_files,
                count =&gt; $num_files);
    </pre> <p>The function _<b>_nx()</b> picks the correct plural form (also for English!) <i>and</i> it is capable of interpolating variables into strings.</p> <p>Have a close look at the order of arguments: The first argument is the string in the singular, the second one is the plural string. The third one is an integer indicating the number of items. This third argument is <i>only</i> used to pick the correct translation. The optionally following arguments make up the hash used for interpolation. In the beginning it is often a little confusing that the variable holding the number of items will usually be repeated somewhere in the interpolation hash.</p> </dd> 
<dt><b>__xn MSGID, MSGID_PLURAL, COUNT, VAR1 =&gt; VAL1, VAR2 =&gt; VAL2, ...</b></dt> 
<dd>Does exactly the same thing as _<b>_nx()</b>. In fact it is a common typo promoted to a feature.</dd> 
<dt><b>__p MSGCTXT, MSGID</b></dt> 
<dd>This is much like __. The &quot;p&quot; stands for &quot;particular&quot;, and the MSGCTXT is used to provide context to the translator. This may be necessary when your string is short, and could stand for multiple things. For example:  <pre>    print __p&quot;Verb, to view&quot;, &quot;View&quot;;
    print __p&quot;Noun, a view&quot;, &quot;View&quot;;
    </pre> <p>The above may be &quot;View&quot; entries in a menu, where View-&gt;Source and File-&gt;View are different forms of &quot;View&quot;, and likely need to be translated differently.</p> <p>A typical usage are GUI programs. Imagine a program with a main menu and the notorious &quot;Open&quot; entry in the &quot;File&quot; menu. Now imagine, there is another menu entry Preferences-&gt;Advanced-&gt;Policy where you have a choice between the alternatives &quot;Open&quot; and &quot;Closed&quot;. In English, &quot;Open&quot; is the adequate text at both places. In other languages, it is very likely that you need two different translations. Therefore, you would now write:</p>  <pre>    __p&quot;File|&quot;, &quot;Open&quot;;
    __p&quot;Preferences|Advanced|Policy&quot;, &quot;Open&quot;;
    </pre> <p>In English, or if no translation can be found, the second argument (MSGID) is returned.</p> <p>This function was introduced in libintl-perl 1.17.</p> </dd> 
<dt><b>__px MSGCTXT, MSGID, VAR1 =&gt; VAL1, VAR2 =&gt; VAL2, ...</b></dt> 
<dd>Like _<b>_p()</b>, but supports variable substitution in the string, like _<b>_x()</b>.  <pre>    print __px(&quot;Verb, to view&quot;, &quot;View {file}&quot;, file =&gt; $filename);
    </pre> <p>See _<b>_p()</b> and _<b>_x()</b> for more details.</p> <p>This function was introduced in libintl-perl 1.17.</p> </dd> 
<dt><b>__np MSGCTXT, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>This adds context to plural calls. It should not be needed very often, if at all, due to the _<b>_nx()</b> function. The type of variable substitution used in other gettext libraries (using sprintf-like sybols, like %s or %1) sometimes required context. For a (bad) example of this:  <pre>    printf (__np(&quot;[count] files have been deleted&quot;,
                &quot;One file has been deleted.\n&quot;,
                &quot;%s files have been deleted.\n&quot;,
                $num_files),
            $num_files);
    </pre> <p>NOTE: The above usage is discouraged. Just use the _<b>_nx()</b> call, which provides inline context via the key names.</p> <p>This function was introduced in libintl-perl 1.17.</p> </dd> 
<dt><b>__npx MSGCTXT, MSGID, MSGID_PLURAL, COUNT, VAR1 =&gt; VAL1, VAR2 =&gt; VAL2, ...</b></dt> 
<dd>This is provided for comleteness. It adds the variable interpolation into the string to the previous method, _<b>_np()</b>. <p>It's usage would be like so:</p>  <pre>    print __npx (&quot;Files being permenantly removed&quot;,
                 &quot;One file has been deleted.\n&quot;,
                 &quot;{count} files have been deleted.\n&quot;,
                 $num_files,
                 count =&gt; $num_files);
    </pre> <p>I cannot think of any situations requiring this, but we can easily support it, so here it is.</p> <p>This function was introduced in libintl-perl 1.17.</p> </dd> 
<dt><b>N__(ARG1)</b></dt> 
<dd>A no-op function that simply echoes its arguments to the caller. Take the following piece of Perl:  <pre>    my @options = (
        &quot;Open&quot;,
        &quot;Save&quot;,
        &quot;Save As&quot;,
    );
    ...
    my $option = $options[1];
    </pre> <p>Now say that you want to have this translatable. You could sometimes simply do:</p>  <pre>    my @options = (
        __&quot;Open&quot;,
        __&quot;Save&quot;,
        __&quot;Save As&quot;,
    );
    ...
    my $option = $options[1];
    </pre> <p>But often times this will not be what you want, for example when you also need the unmodified original string. Sometimes it may not even work, for example, when the preferred user language is not yet determined at the time that the list is initialized.</p> <p>In these cases you would write:</p>  <pre>    my @options = (
        N__&quot;Open&quot;,
        N__&quot;Save&quot;,
        N__&quot;Save As&quot;,
    );
    ...
    my $option = __($options[1]);
    # or: my $option = dgettext ('my-domain', $options[1]);
    </pre> <p>Now all the strings in @options will be left alone, since N__() returns its arguments (one ore more) unmodified. Nevertheless, the string extractor will be able to recognize the strings as being translatable. And you can still get the translation later by passing the variable instead of the string to one of the above translation functions.</p> </dd> 
<dt><b>N__n (MSGID, MSGID_PLURAL, COUNT)</b></dt> 
<dd>Does exactly the same as N__(). You will use this form if you have to mark the strings as having plural forms.</dd> 
<dt><b>N__p (MSGCTXT, MSGID)</b></dt> 
<dd>Marks <b>MSGID</b> as N__() does, but in the context <b>MSGCTXT</b>.</dd> 
<dt><b>N__np (MSGCTXT, MSGID, MSGID_PLURAL, COUNT)</b></dt> 
<dd>Marks <b>MSGID</b> as N_<b>_n()</b> does, but in the context <b>MSGCTXT</b>.</dd>
</dl> <h2>EXPORTED VARIABLES</h2>
<p>The module exports several variables into your namespace:</p>
<dl> 
<dt><b>%_</b><b>_</b></dt> 
<dd>A tied hash. Its keys are your original messages, the values are their translations:  <pre>    my $title = &quot;&lt;h1&gt;$__{'My Homepage'}&lt;/h1&gt;&quot;;
    </pre> <p>This is much better for your translation team than</p>  <pre>    my $title = __&quot;&lt;h1&gt;My Homepage&lt;/h1&gt;&quot;;
    </pre> <p>In the second case the HTML code will make it into the translation database and your translators have to be aware of HTML syntax when translating strings.</p> <p><b>Warning:</b> Do <i>not</i> use this hash outside of double-quoted strings! The code in the tied hash object relies on the correct working of the function <b>caller()</b> (see &quot;perldoc -f caller&quot;), and this function will report incorrect results if the tied hash value is the argument to a function from another package, for example:</p>  <pre>  my $result = Other::Package::do_it ($__{'Some string'});
    </pre> <p>The tied hash code will see &quot;Other::Package&quot; as the calling package, instead of your own package. Consequently it will look up the message in the wrong text domain. There is no workaround for this bug. Therefore:</p> <p>Never use the tied hash interpolated strings!</p> </dd> 
<dt><b>$_</b><b>_</b></dt> 
<dd>A reference to &quot;%__&quot;, in case you prefer:  <pre>     my $title = &quot;&lt;h1&gt;$__-&gt;{'My Homepage'}&lt;/h1&gt;&quot;;
    </pre> </dd>
</dl> <h2>CLASS METHODS</h2>
<p>The following class methods are defined:</p>
<dl> 
<dt><b>options</b></dt> 
<dd>Returns a space-separated list of all '--keyword' and all '--flag' options for <b><a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</b>, when extracting strings from Perl source files localized with <b>Locale::TextDomain</b>. <p>The option should rather be called <b>xgettextDefaultOptions</b>. With regard to the typical use-case, a shorter name has been picked:</p>  <pre>    xgettext `perl -MLocale::TextDomain -e 'print Locale::TextDomain-&gt;options'`
    </pre> <p>See &lt;https://www.gnu.org/software/gettext/manual/html_node/xgettext-Invocation.html&gt; for more information about the xgettext options '--keyword' and '--flag'.</p> <p>If you want to disable the use of the xgettext default keywords, you should pass an option '--keyword=&quot;&quot;' to xgettext before the options returned by this method.</p> <p>If you doubt the usefulness of this method, check the output on the command-line:</p>  <pre>    perl -MLocale::TextDomain -e 'print Locale::TextDomain-&gt;options'
    </pre> <p>Nothing that you want to type yourself.</p> <p>This method was added in libintl-perl 1.28.</p> </dd> 
<dt><b>keywords</b></dt> 
<dd>Returns a space-separated list of all '--keyword' options for <b><a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</b> so that all translatable strings are properly extracted. <p>This method was added in libintl-perl 1.28.</p> </dd> 
<dt><b>flags</b></dt> 
<dd>Returns a space-separated list of all '--flag' options for <b><a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</b> so that extracted strings are properly flagged. <p>This method was added in libintl-perl 1.28.</p> </dd>
</dl> <h2>PERFORMANCE</h2>
<p>Message translation can be a time-consuming task. Take this little example:</p>

<pre>    1: use Locale::TextDomain ('my-domain');
    2: use POSIX (:locale_h);
    3: 
    4: setlocale (LC_ALL, '');
    5: print __&quot;Hello world!\n&quot;;
</pre>
<p>This will usually be quite fast, but in pathological cases it may run for several seconds. A worst-case scenario would be a Chinese user at a terminal that understands the codeset Big5-HKSCS. Your translator for Chinese has however chosen to encode the translations in the codeset EUC-TW.</p>
<p>What will happen at run-time? First, the library will search and load a (maybe large) message catalog for your textdomain 'my-domain'. Then it will look up the translation for &quot;Hello world!\n&quot;, it will find that it is encoded in EUC-TW. Since that differs from the output codeset Big5-HKSCS, it will first load a conversion table containing several ten-thousands of codepoints for EUC-TW, then it does the same with the smaller, but still very large conversion table for Big5-HKSCS, it will convert the translation on the fly from EUC-TW into Big5-HKSCS, and finally it will return the converted translation.</p>
<p>A worst-case scenario but realistic. And for these five lines of codes, there is not much you can do to make it any faster. You should understand, however, <i>when</i> the different steps will take place, so that you can arrange your code for it.</p>
<p>You have learned in the section &quot;DESCRIPTION&quot; that line 1 is responsible for locating your message database. However, the <b>use()</b> will do nothing more than remembering your settings. It will not search any directories, it will not load any catalogs or conversion tables.</p>
<p>Somewhere in your code you will always have a call to <b>POSIX::setlocale()</b>, and the performance of this call may be time-consuming, depending on the architecture of your system. On some systems, this will consume very little time, on others it will only consume a considerable amount of time for the first call, and on others it may always be time-consuming. Since you cannot know, how <b>setlocale()</b> is implemented on the target system, you should reduce the calls to <b>setlocale()</b> to a minimum.</p>
<p>Line 5 requests the translation for your string. Only now, the library will actually load the message catalog, and only now will it load eventually needed conversion tables. And from now on, all this information will be cached in memory. This strategy is used throughout libintl-perl, and you may describe it as 'load-on-first-access'. Getting the next translation will consume very little resources.</p>
<p>However, although the translation retrieval is somewhat obfuscated by an operator-like function call, it is still a function call, and in fact it even involves a chain of function calls. Consequently, the following example is probably bad practice:</p>

<pre>    foreach (1 .. 100_000) {
        print __&quot;Hello world!\n&quot;;
    }
</pre>
<p>This example introduces a lot of overhead into your program. Better do this:</p>

<pre>    my $string = __&quot;Hello world!\n&quot;;
    foreach (1 .. 100_000) {
        print $string;
    }
</pre>
<p>The translation will never change, there is no need to retrieve it over and over again. Although libintl-perl will of course cache the translation read from the file system, you can still avoid the overhead for the function calls.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::Messages</b>(3pm), <b>Locale::gettext_pp</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3)</p>
