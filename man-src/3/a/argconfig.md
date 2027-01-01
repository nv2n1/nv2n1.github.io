---
title: "argconfig(3)"
name: "argconfig"
section: "3"
letter: "a"
url: "/docs/linux/man/3-argconfig/"
description: "FBB::ArgConfig – A singleton class processing program arguments"
---

<p>FBB::ArgConfig – A singleton class processing program arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/argconfig&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Singleton class (see Gamma <i>et al.</i>, 1995) built around <b>getopt_long()</b>(3). The class handles short- and long command-line options, as well as configuration files.</p>
<p>In addition to the standard command-line options the various <i>option</i> members also recognize long options as keys, optionally followed by a colon and an option value are also recognized. E.g., an option <i>--input filename</i> can be specified in the configuration file like</p>
<pre>    input: filename
        </pre><p>or</p><pre>    input filename
        </pre><p>Options without arguments should probably not use the colon, although it is accepted by <i>ConfigArg</i>. E.g., for the option <i>--verbose</i> both forms are accepted:</p><pre>verbose
verbose:
    </pre>
 <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::Arg</b>, <br/> <b>FBB::ConfigFile</b></p> <h2>ENUMERATION</h2>
<p>The <b>FBB::ArgConfig::Type</b> enumeration is inherited from the <b>FBB::Arg</b> class. It is used to specify whether or not long options require arguments. It defines the following values: <b>NoArg, Required, Optional</b>.</p>
<dl> 
<dt>o</dt> 
<dd><b>NoArg</b>: the long option does not use an argument;</dd> 
<dt>o</dt> 
<dd><b>Required</b>: the long option requires an argument value;</dd> 
<dt>o</dt> 
<dd><b>Optional</b>: the long option may optionally be provided with an argument value;  </dd>
</dl>
<p>These values are used when defining long options (like <i>--version</i>), which are defined as objects of the (nested inherited) class <b>FBB::Arg::LongOption</b> (in the context of <i>ArgConfig</i> this is identical to <b>FBB::ArgConfig::LongOption</b>.</p> <h2>THE NESTED INHERITED CLASS FBB::Arg::LongOption</h2>
<p>Long options are defined using objects of the nested class <b>FBB::Arg::LongOption</b>. This class provides the following constructors:</p>
<dl> 
<dt>o</dt> 
<dd><b>FBB::Arg::LongOption(char const *name, FBB::Arg::Type type =</b> <b>FBB::Arg::NoArg)</b>: <br/> This constructor is used to define a long option for which no corresponding short option is defined. The parameter <i>name</i> is the name of the long option (without specifying the -- characters which are only required when specifying a long option when calling a program).</dd> 
<dt>o</dt> 
<dd><b>FBB::Arg::LongOption(char const *name, int optionChar)</b>: <br/> This constructor is used to define a long option for which a corresponding short option is defined. The parameter <i>name</i> is the name of the long option (without specifying the -- characters which are only required when specifying a long option when calling a program).  </dd>
</dl>
<p>To define long options use the following procedure:</p>
<dl> 
<dt>o</dt> 
<dd>First, construct an array <pre>    FBB::Arg::LongOption longOptions[] = { c1, c2, ..., cn };
        </pre> Where <i>c1, c2, ..., cn</i> are <i>n</i> constructor invocations of <b>FBB::Arg::LongOption()</b> constructors</dd> 
<dt>o</dt> 
<dd>Next, pass <i>longOptions, LongOptions + n</i> as arguments to an <i>Arg::initialize</i> member that supports long options.  </dd>
</dl>
<p>Objects of the class <i>LongOptions</i> are normally used internally by the <i>ArgConfig</i> object, but they can also be used outside of the <i>ArgConfig</i> object. For that situation the following members are available:</p>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;longName() const</b>: <br/> returns the <i>LongOption’s</i> long option name;</dd> 
<dt>o</dt> 
<dd><b>int optionChar() const</b>: <br/> returns the <i>LongOption’s</i> option character (or one of the <i>Arg::Type</i> enumeration values if there is no option character associated with the <i>LongOption</i>).  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<p>Since the class is a <i>Singleton</i>, no public constructors are available. Instead, static members are offered to initialize and access the single <b>ArgConfig</b> object.</p> <h2>STATIC MEMBERS</h2>
<p>All <i>initialize</i> members initialize the <b>FBB::ArgConfig</b> singleton, and can only be called once. An exception is thrown when called multiple times. All <i>initialize</i> members return a reference to the initialized <i>ArgConfig</i> singleton object.</p>
<p>All <i>initialize</i> members define the parameters <i>argc</i> and <i>argv</i> which are interpreted as <i>main’s</i> <i>argc</i> and <i>argv</i> parameters. When an <i>argv</i> element points to two consecutive dashes (<i>--</i>) then that element is ignored, and all of <i>argv’s</i> subsequent elements are considered arguments instead of options.</p>
<dl> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;ArgConfig::initialize(char const *optstring, int argc,</b> <b>char **argv, [std::string const &amp;fname,] Comment cType = KeepComment,</b> <b>SearchCasing sType = SearchCaseSensitive, Indices iType =</b> <b>IgnoreIndices)</b>: <br/> The parameter <i>optstring</i> is a null-terminated byte string (NTBS) optionally starting with a + character, but otherwise containing option characters. One or two colons may be postfixed to option characters:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>a single colon (:) indicates that the option requires an option value.</dd> 
<dt>o</dt> 
<dd>a double colon (::) indicates that the option has an optional argument. With short options the option value is considered absent unless it is attached to the short option (e.g., <i>-tvalue</i>). Long options optionally accepting arguments should always immediately be followed by an assignment character (=), immediately followed by the option’s value (which must start with a non-blank character). E.g., <i>--value=</i> indicates an absent option value, <i>--value=text</i> indicates the option’s value equals <i>text</i>. If an option value itself contains blanks, it must be surrounded by single or double quotes (e.g., <i>-t’this value’</i>, or <i>--text=’this value’</i>). The surrounding quotes are not part of the option’s value.</dd>
</dl> 
<dl> 
 
<dd>When <i>optstring’s</i> first character is + then all non-specified options are considered arguments, appearing in the final arguments list at their current argument positions. E.g., when <i>optstring</i> is <i>+ab</i> and no long options are defined, then calling <pre>    prog -a -z -b -yvalue --long arg1 arg2
    </pre> results in the member <i>argv</i> returning a vector containing the elements <i>-z, -yvalue, --long, arg1,</i> and <i>arg2</i>. If <i>optstring’s</i> first character isn’t + and an undefined option is encountered then an exception is thrown.</dd> 
 
<dd>The <i>fname</i> argument is optional. If provided, a configuration file by the specified name is opened (and must exist); if omitted the <i>ArgConfig</i> is created without using a configuration file. In the latter case a configuration file may be specified later using the <i>open</i> member inherited from <i>ConfigFile</i>.</dd> 
 
<dd>The final three parameters are <i>ConfigFile</i> parameters, receiving the shown default values. This constructor returns a reference to the singleton object, allowing code initializing <b>ArgConfig</b> to use the initialized object immediately.</dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;ArgConfig::initialize(int accept. char const</b> <b>*optstring, int argc, char **argv, [std::string const &amp;fname,] Comment</b> <b>cType = KeepComment, SearchCasing sType = SearchCaseSensitive, Indices</b> <b>iType = IgnoreIndices)</b>: <br/> Acts like the previous member, but in addition defines the parameter <i>accept</i> specifying an option character from where all subsequent arguments and options are considered arguments. To ignore <i>accept</i> the value 0 (not the character ’0’) can be specified or an <i>initialize</i> members can be used that does not define an <i>accept</i> parameter.</dd> 
 
<dd>When arguments contain both an <i>accept</i> option and two consecutive dashes then the first one is interpreted, resulting in all remaining <i>argv</i> elements being interpreted as mere arguments. For example, when specifying <i>initialize(’t’, ...)</i> and calling <pre>    prog one -ttwo -c -- three
    </pre> then the member <i>argv</i> returns a vector containing the elements <i>one, -tttwo, -c, --</i>, and <i>three</i> (see also the member <i>beyondDashes</i> below).</dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;ArgConfig::initialize(char const *optstring,</b> <b>ArgConfig::LongOption const *const begin, ArgConfig::LongOption const</b> <b>*const end, int argc, char **argv, [std::string const &amp;fname,] Comment</b> <b>cType = KeepComment, SearchCasing sType = SearchCaseSensitive, Indices</b> <b>iType = IgnoreIndices)</b>: <br/> Acts like the first <i>ArgConfig::initialize</i> member, but in addition defines two parameters specifying the range of elements of an array of <i>ArgConfig::LongOption</i> objects specifying long options. The parameter <i>begin</i> points to the first element of the range, the parameter <i>end</i> points just beyond the last element of the range. E.g., after defining <pre>    FBB::ArgConfig::LongOption longOptions[] = { c1, c2, ..., cn };
    </pre> the arguments passed to <i>begin</i> and <i>end</i> could be specified as <pre>    initialize(..., longOptions, longOptions + size(longOptions), ...);
    </pre>  </dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig const &amp;ArgConfig::initialize(char const *accept,</b> <b>char const *optstring, int argc, char **argv)</b>: <br/> Acts like the previous member, but the parameter <i>accept</i> specifies (short) option characters from where all subsequent arguments and options are considered arguments. Specify an empty string if no <i>accept</i> characters are defined.</dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;ArgConfig::initialize(int accept, char const</b> <b>*optstring, LongOption const *const begin, LongOption const *const</b> <b>end, int argc, char **argv, [std::string const &amp;fname,] Comment cType</b> <b>= KeepComment, SearchCasing sType = SearchCaseSensitive, Indices iType</b> <b>= IgnoreIndices)</b>: <br/> Acts like the previous <i>ArgConfig::initialize</i> member, but in addition defines an <i>accept</i> parameter as defined by the second <i>ArgConfig::initialize</i> member.</dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig const &amp;ArgConfig::initialize(char const *accept,</b> <b>char const *optstring, LongOption const *const begin,</b> <b>LongOption const *const end, int argc, char **argv,</b> <b>[std::string const &amp;fname,] Comment cType = KeepComment,</b> <b>SearchCasing sType = SearchCaseSensitive, Indices iType</b> <b>= IgnoreIndices)</b>: <br/> Acts like the previous member, but the parameter <i>accept</i> specifies (short) option characters from where all subsequent arguments and options are considered arguments. Specify an empty string if no <i>accept</i> characters are defined.</dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;ArgConfig::instance()</b>: <br/> Once an <i>ArgConfig::initialize</i> member has been called this member can be called from anywhere in the program (and it can be called multiple times), returning a reference to the initialized <b>ArgConfig</b> object.</dd> 
 
<dd>If it is called before an <i>ArgConfig::initialize</i> member has been called an exception is thrown.  </dd> 
<dt>o</dt> 
<dd><b>FBB::ArgConfig &amp;instance()</b>: <br/> Returns the instance of the <b>ArgConfig</b> object, available after calling one of the <b>ArgConfig::initialize</b> members. If called before initialization, an <i>FBB::Exception</i> exception is thrown. )</dd>
</dl> <h2>NON-STATIC MEMBER FUNCTIONS</h2>
<p>All public members of the <b>Arg</b> and <b>ConfigFile</b> classes are also supported by the <i>ArgConfig</i> class. As several <i>Arg::option</i> members were reimplemented by <i>ArgConfig</i> all <i>option</i> members are covered below. All other members inherit straight from the classes <b>Arg</b> and <b>ConfigFile</b>. Refer to their man pages for details.</p>
<p>All <i>option</i> members covered below consider both arguments and options listed in a configuration file (if specified or called by the <b>ConfigFile</b>(3bobcat) <i>open</i> member)</p>
<p>To use the <i>option</i> members only considering arguments explicitly call the required <i>FBB::Arg</i> <i>option</i> member. E.g.,</p>
<pre>    ArgConfig args{ ... };
    std::cout &lt;&lt; args::Args::option(’a’) &lt;&lt; ’\n’;
    </pre><p>To only use configuration file option specifications use <b>configfile</b>(3obcat)) members (e.g., <i>beginEndRE</i>).</p><dl> 
<dt>o</dt> 
<dd><b>size_t option(int option) const</b>: <br/> Returns the number of times `option’ (or its long option synonym, if defined) was specified as command line option or as as a configuration file option;</dd> 
<dt>o</dt> 
<dd><b>size_t option(std::string const &amp;options) const</b>: <br/> Returns the total number of times any of the characters specified in the `options’ string (or their long option synonyms) was specified as command line option or as as a configuration file option;</dd> 
<dt>o</dt> 
<dd><b>size_t option(string *value, int option) const</b>: <br/> Returns the number of times the provided option (or its long option synonym) was present as either a command line option or as a configuration file option. If the return value is non-zero then the value of the first occurrence of this option (first checking the command line options; then checking the configuration file) is stored in <i>*value</i>, which is left untouched if `option’ was not present. 0 may be specified for <b>value</b> if the option does not have a value or if the value should not be stored;</dd> 
<dt>o</dt> 
<dd><b>size_t option(size_t idx, string *value, int option) const</b>: <br/> This member acts identically to the <b>Arg</b><i>::option</i> member having the identical prototype. It does not consider the configuration file but merely considers the command line arguments, returning the number of times the provided option (or its long option synonym) was present. If the return value is non-zero then the value of the <i>idx</i>th occurrence (0-based offset) of this option is stored in <i>*value</i>, which is left untouched if `option’ was not present or if <i>idx</i> is or exceeds the number of specifications of the provided option. 0 may be specified for <b>value</b> if the option does not have a value or if the value should not be stored;</dd> 
<dt>o</dt> 
<dd><b>size_t option(size_t *idx, string *value, int option) const</b>: <br/> This member acts identically to the <b>Arg</b><i>::option</i> member having the identical prototype. It does not consider the configuration file, but merely considers the command line arguments, returning the number of times the provided option (or its long option synonym) was present. If the return value is non-zero then the offset (within the series of <i>option</i> specifications) of the first option having a non-empty option value is returned in <i>*idx</i>, while its option value is stored in <i>*value</i>. Both <i>*value</i> and <i>*idx</i> are left untouched if `option’ was not present. 0 may be specified for <b>value</b> if the option does not have a value or if the value should not be stored;</dd> 
<dt>o</dt> 
<dd><b>size_t option(string *value, char const *longOption) const</b>: <br/> Returns the number of times the specified long option (not having a single-character synonym) was present as either a command line option or in the configuration file. If found, then the value found at the first occurrence of the option (first considering the command line options, then the configuration file) is stored in <i>*value</i>. The string pointed to by <i>value</i> is left untouched if the long option was not present. 0 may be specified for <b>value</b> if the option does not have a value or if the value should not be stored;</dd> 
<dt>o</dt> 
<dd><b>size_t option(size_t idx, string *value,</b> <b>char const * longOption) const</b>: <br/> This member acts identically to the <b>Arg</b><i>::option</i> member having the identical prototype. It does not consider the configuration file, but merely considers the command line arguments, returning the number of times the provided long option (not having a single-character synonym) was present. If the return value is non-zero then the value of the <i>idx</i>th occurrence (0-based offset) of this long option is stored in <i>*value</i>, which is left untouched if the long option was not present or if <i>idx</i> is or exceeds the number of specifications of the provided long option. 0 may be specified for <b>value</b> if the long option does not have a value or if the value should not be stored;</dd> 
<dt>o</dt> 
<dd><b>size_t option(size_t *idx, string *value, int longOption) const</b>: <br/> This member acts identically to the <b>Arg</b><i>::option</i> member having the identical prototype. It does not consider the configuration file, but merely considers the command line arguments, returning the number of times the provided long option (not having a single-character synonym) was present. If the return value is non-zero then the offset (within the series of this long option specifications) of the first long option having a non-empty option value is returned in <i>*idx</i>, while its option value is stored in <i>*value</i>. Both <i>*value</i> and <i>*idx</i> are left untouched if long option was not present. 0 may be specified for <b>value</b> if the long option does not have a value or if the value should not be stored.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/argconfig&gt;
#include &lt;bobcat/exception&gt;
using namespace std;
using namespace FBB;
ArgConfig::LongOption lo[] =
{
    ArgConfig::LongOption{&quot;option&quot;, ’o’},
    ArgConfig::LongOption{&quot;value-option&quot;, ’v’}
};
class X
{
    ArgConfig &amp;d_arg;
    public:
        X();
        void function();
};
X::X()
:
    d_arg(ArgConfig::instance())
{}
void X::function()
{
    if (d_arg.nArgs() == 0)
        throw Exception() &lt;&lt; &quot;Provide the name of a config file as 1st arg&quot;;
    cout &lt;&lt; &quot;Counting &quot; &lt;&lt; d_arg.option(’o’) &lt;&lt; &quot; instances of -o or &quot;
                                                            &quot;--option\n&quot;;
    d_arg.open(d_arg[0]);       // Now open the config file explicitly
                            // (alternatively: use a constructor expecting
                            // a file name)
    cout &lt;&lt; &quot;Counting &quot; &lt;&lt; d_arg.option(’o’) &lt;&lt; &quot; instances of -o or &quot;
                                                            &quot;--option\n&quot;;
    string optval;
    size_t count = d_arg.option(&amp;optval, ’v’);
    cout &lt;&lt; &quot;Counting &quot; &lt;&lt; count &lt;&lt;
                        &quot; instances of -v or --value-option\n&quot;;
    if (count)
        cout &lt;&lt; &quot;Option value = &quot; &lt;&lt; optval &lt;&lt; endl;
}
int main(int argc, char **argv)
try
{
    ArgConfig::initialize(&quot;ov:&quot;, lo, lo + 2, argc, argv);
    X x;
    x.function();
}
catch (Exception const &amp;err)
{
    cout &lt;&lt; &quot;Terminating &quot; &lt;&lt; err.what() &lt;&lt; endl;
    return 1;
}
    </pre>
 <h2>FILES</h2>
<p><i>bobcat/argconfig</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>arg</b>(3bobcat), <b>configfile</b>(3obcat), <b>bobcat</b>(7)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
