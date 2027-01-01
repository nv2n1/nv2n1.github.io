---
title: "cmdfinder(3)"
name: "cmdfinder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmdfinder/"
description: "FBB::CmdFinder – Determine (member) function associated with a command"
---

<p>FBB::CmdFinder – Determine (member) function associated with a command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/cmdfinder&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>Objects of the class <b>CmdFinder</b> determine which (member) function to call given a command. Although associations between commands and (member) functions are often defined in a switch, a switch is not the preferred way to define these associations because of the fect that the maintainability and clarity of switches suffer for even moderately large command sets. Moreover, the switch is hardly ever self-supporting, since usually some command-processing is required to determine command/<b>case</b>-value associations.</p>
<p>The alternative (and preferred) approach, which is also taken by <b>CmdFinder</b> is to define an array of pointers to (member) functions, and to define the associations between commands and member functions as a mapping of commands to array indices. Plain associations between (textual) commands and functions to be called can also easily be defined using a <b>std::map</b> or other hash-type data structure. However, the syntactical requirements for such a <b>std::map</b> structure are non-trivial, and besides: user-entered commands often require some preprocessing before a command can be used as an index in a <b>std::map</b>.</p>
<p>The class <b>CmdFinder</b> is an attempt to offer a versatile implementation of associations between commands and (member) functions. In particular, the class offers the following features:</p>
<dl> 
<dt>o</dt> 
<dd>Associations between textual commands and (member) functions are defined in a simple array of pairs: the first element defining a command, the second element containing the address of the function associated with the command. The function addresses may either be addresses of free or static member functions or they may be defined as member function addresses.</dd> 
<dt>o</dt> 
<dd>Commands may be used `as-is’, or the first word in a <b>std::string</b> may be used as the command;</dd> 
<dt>o</dt> 
<dd>Commands may be specified case sensitively or case insensitively;</dd> 
<dt>o</dt> 
<dd>Commands may have to be specified in full, or unique abbreviations of the commands may be accepted;</dd> 
<dt>o</dt> 
<dd>Several types are defined by the class <b>CmdFinder</b>, further simplifying the deriviation of classes from <b>CmdFinder</b>.  </dd>
</dl>
<p>The class <b>CmdFinder</b> itself is defined as a template class. This template class should be used as a base class of a user-defined derived class defining the array of command-function associations. The class <b>CmdFinder</b> itself is a derived class of the class <b>CmdFinderBase</b>, defining some template-independent functionality that is used by <b>CmdFinder</b>. The enumeration and member functions sections below also contain the members that are available to classes derived from <b>CmdFinder</b>, but which are actually defined in the class <b>CmdFinderBase</b>.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::CmdFinderBase</b></p> <h2>ENUMERATION</h2>
<p>The enumeration <b>Mode</b> is defined in the class <b>CmdFinderBase</b>. It contains the following values, which may be combined by the <b>bit_or</b> operator to specify the <b>CmdFinder</b> object’s required mode of operation:</p>
<dl> 
<dt>o</dt> 
<dd><b>USE_FIRST</b>: <br/> This value can be specified when the first word (any white-space separated series of characters) of a provided textual command should be used as the command to find. Both the command that is used and any trailing information that may be present can be obtained from the <b>CmdFinder</b> object. By default, the complete content of the a provided command is used.</dd> 
<dt>o</dt> 
<dd><b>UNIQUE</b>: <br/> This value can be specified when any unique abbreviation of a command may be accepted. Assuming that the commands <i>help</i> and <i>version</i> are defined, then the following (non-exhaustive) series are all accepted as specifications of the <i>help</i> command if <b>UNIQUE</b> is specified: <i>h, he,</i> <i>el, p</i>. By default the command must match a command-key as found in the array of command-function associations exactly.</dd> 
<dt>o</dt> 
<dd><b>INSENSITIVE</b>: <br/> When this value is specified, commands may be specified disregarding letter-casing. E.g., when <b>INSENSITIVE</b> is specified, both <i>Help</i> and <i>HELP</i> are recognized as <i>help</i>. By default, letter casing is obeyed. So, by default a full, literal match between provided command and predefined command-keys is required.</dd>
</dl> <h2>TEMPLATE TYPE PARAMETER</h2>
<p>The template class <b>CmdFinder</b> has one template type parameter, which is the prototype of the functions defined in the array of command-function associations. This type becomes available as the typename <b>FunctionPtr</b> (defined by the class <b>CmdFinder</b> in the class that is derived from <b>CmdFinder</b>).</p> <h2>PROTECTED DEFINED TYPES</h2>
<p>The following (<b>protected</b>) types are defined by the template class <b>CmdFinder</b>:</p>
<dl> 
<dt>o</dt> 
<dd><b>FunctionPtr</b>: <br/> This type represents a pointer to the functions whose addresses are stored in the array of command-function associations.</dd> 
<dt>o</dt> 
<dd><b>Entry</b>: <br/> This type represents the type <b>std::pair&lt;char const *,</b> <b>FunctionPtr&gt;</b>. Its <i>first</i> field is the name of a command, its <i>second</i> field is the function address associated with the command name.  </dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>CmdFinder&lt;FunctionPtr&gt;(Entry const *begin, Entry const *end,</b> <b>size_t mode = 0)</b>: <br/> This constructor is defined in the <b>protected</b> section of the <b>CmdFinder</b> class. Its parameters <i>begin</i> and <i>end</i> define the half-open range of <b>Entry</b> objects, defining the associations between commands and functions. The parameter <i>begin</i> should be initialized to the first element of an array of <b>Entry</b> objects, the parameter <i>end</i> must point just beyond the last element of the array. The parameter <i>mode</i> may be speified using any combination of values of the <b>Mode</b> enumeration, using the <b>bit_or</b> operator to combine multiple values. When a non-supported value is specified for <i>mode</i>, an <b>FBB::Exception</b> exception is thrown.</dd> 
<dt>o</dt> 
<dd><b>Note</b>: <br/> There is no default constructor.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>PUBLIC MEMBER FUNCTION</h2>
<dl> 
<dt>o</dt> 
<dd><b>setMode(size_t mode)</b>: <br/> This member function (defined in the class <b>CmdFinderBase</b>) may be called to redefine the mode of the <b>CmdFinder</b> object. The <i>mode</i> parameter should be initialized subject to the same restrictions as mentioned with the <b>CmdFinder</b>’s constructor.  </dd>
</dl> <h2>PROTECTED MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>std::string const &amp;beyond() const</b>: <br/> This member function returns the text that may have been entered beyond the command (if <b>Mode</b> value <b>USE_FIRST</b> was specified). It is empty if no text beyond the command was encountered. It is initially empty, and will be redefined at each call of <b>findCmd()</b> (see below).</dd> 
<dt>o</dt> 
<dd><b>std::string const &amp;cmd() const</b>: <br/> This member returns the original (untransformed) command as encountered by the <b>CmdFinder</b> object. It is initially empty, and will be redefined at each call of <b>findCmd()</b> (see below). object.</dd> 
<dt>o</dt> 
<dd><b>size_t count() const</b>: <br/> This member function returns the number of commands matching the command that is passed to the function <b>findCmd()</b> (see below). Its return value is 0 when <b>findCmd()</b> hasn’t been called yet and is updated at each new call of <b>findCmd()</b>.</dd> 
<dt>o</dt> 
<dd><b>FunctionPtr findCmd(std::string const &amp;cmd)</b>: <br/> Regarding the <b>CmdFinder</b> object’s <b>mode</b> setting, this function returns the address of the function to call given the provided command. By default, if no match was found, the address of the function stored in the last element of the array of command-function associations is returned (i.e, element <i>end[-1]</i>).</dd> 
<dt>o</dt> 
<dd><b>void swap(CmdFinderBase &amp;other)</b>: <br/> The current and <i>other</i> object are swapped.  </dd>
</dl> <h2>PROTECTED DATA MEMBERS</h2>
<p>The class <b>CmdFinder</b> has access to some protected data members of the class <b>CmdFinderBase</b>, which should not be used or modified by classes derived from <b>CmdFinder</b>.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;bobcat/cmdfinder&gt;
using namespace std;
using namespace FBB;
// Define a class `Command’ in which the array s_action defines the
// command-function associations. Command is derived from CmdFinder,
// specifying the prototype of the member functions to be called
class Command: public CmdFinder&lt;bool (Command::*)() const&gt;
{
    static Entry s_action[];
    bool add() const                       // some member functions
    {
        cout &lt;&lt; &quot;add called: command was `&quot; &lt;&lt; cmd() &lt;&lt; &quot;’\n&quot;;
        if (beyond().length())
            cout &lt;&lt; &quot;Beyond &quot; &lt;&lt; cmd() &lt;&lt; &quot; `&quot; &lt;&lt; beyond() &lt;&lt; &quot;’\n&quot;;
        return true;
    }
    bool error() const
    {
        cout &lt;&lt; &quot;unrecognized command: `&quot; &lt;&lt; cmd() &lt;&lt; &quot;’ called\n&quot; &lt;&lt;
                count() &lt;&lt; &quot; matching alternatives found\n&quot;;
        return true;
    }
    bool quit() const
    {
        cout &lt;&lt; &quot;quit called: quitting this series\n&quot;;
        return false;
    }
    public:
        Command();                      // Declare the default constructor
        bool run(std::string const &amp;cmd)    // run a command
        {
            return (this-&gt;*findCmd(cmd))(); // execute the command matching
                                            // ’cmd’
        }
};
// Define command-function associations. Note that the last is given an empty
// command-text. This is not required, a command text could have been
// specified for the last command as well.
Command::Entry Command::s_action[] =
{
    Entry(&quot;add&quot;,    &amp;Command::add),
    Entry(&quot;quit&quot;,   &amp;Command::quit),
    Entry(&quot;&quot;,       &amp;Command::error),
};
// Define the default constructor
Command::Command()                       // Define the default constructor
:                               // Note the use of `FunctionPtr’
    CmdFinder&lt;FunctionPtr&gt;(s_action, s_action +
                                    sizeof(s_action) / sizeof(Entry))
{}
void run(Command &amp;cmd, char const *descr, size_t mode = 0)
{
    if (mode)
        cmd.setMode(mode);
    cout &lt;&lt; &quot;Enter 5 x a command using &quot; &lt;&lt; descr &lt;&lt; &quot;.\n&quot;;
    for (size_t idx = 0; idx++ &lt; 5; )
    {
        cout &lt;&lt; &quot;Enter command &quot; &lt;&lt; idx &lt;&lt; &quot;: &quot;;
        string text;
        getline(cin, text);
        if (!cmd.run(text))     // run a command
            break;
    }
}
int main()
{
    Command cmd;                // define a command
                                // enter 5 commands using the default mode
    run (cmd, &quot;the default mode&quot;);
    run (cmd, &quot;abbreviated commands&quot;, Command::UNIQUE);
    run (cmd, &quot;abbreviated case-insensitive commands&quot;,
                                   Command::UNIQUE | Command::INSENSITIVE);
    run (cmd, &quot;abbreviated command lines&quot;,
                                   Command::USE_FIRST | Command::UNIQUE);
    run (cmd, &quot;abbreviated case-insensitive command lines&quot;,
                                   Command::USE_FIRST | Command::UNIQUE |
                                                        Command::INSENSITIVE);
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/cmdfinder</i> - defines the class interface <br/> <i>bobcat/cmdfinderbase</i> - defines the base class of <b>CmdFinder</b>.</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>cmdfinderbase</b>(3bobcat), <b>exception</b>(3bobcat)</p> <h2>BUGS</h2>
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
