---

title: "zshroadmap(1)"
name: "zshroadmap"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zshroadmap/"
description: "zshroadmap – informal introduction to the zsh manual The Zsh Manual, like the shell itself, is large and often complicated. This section of the manual provides some pointers to areas of the shell that are likely to be of particular interest to new users, and indicates where in the rest of the manual the documentation is to be found."
---

<p>zshroadmap – informal introduction to the zsh manual The Zsh Manual, like the shell itself, is large and often complicated. This section of the manual provides some pointers to areas of the shell that are likely to be of particular interest to new users, and indicates where in the rest of the manual the documentation is to be found.</p> <h2>WHEN THE SHELL STARTS</h2>
<p>When it starts, the shell reads commands from various files. These can be created or edited to customize the shell. See the section Startup/Shutdown Files in <i><a href="/docs/linux/man/1-zsh/">zsh</a></i>(1).</p>
<p>If no personal initialization files exist for the current user, a function is run to help you change some of the most common settings. It won't appear if your administrator has disabled the <b>zsh/newuser</b> module. The function is designed to be self-explanatory. You can run it by hand with `<b>autoload -Uz zsh-newuser-install; zsh-newuser-install -f</b>'. See also the section `User Configuration Functions' in <i><a href="/docs/linux/man/1-zshcontrib/">zshcontrib</a></i>(1).</p> <h2>INTERACTIVE USE</h2>
<p>Interaction with the shell uses the builtin Zsh Line Editor, ZLE. This is described in detail in <i><a href="/docs/linux/man/1-zshzle/">zshzle</a></i>(1).</p>
<p>The first decision a user must make is whether to use the Emacs or Vi editing mode as the keys for editing are substantially different. Emacs editing mode is probably more natural for beginners and can be selected explicitly with the command <b>bindkey -e</b>.</p>
<p>A history mechanism for retrieving previously typed lines (most simply with the Up or Down arrow keys) is available; note that, unlike other shells, zsh will not save these lines when the shell exits unless you set appropriate variables, and the number of history lines retained by default is quite small (30 lines). See the description of the shell variables (referred to in the documentation as parameters) <b>HISTFILE</b>, <b>HISTSIZE</b> and <b>SAVEHIST</b> in <i><a href="/docs/linux/man/1-zshparam/">zshparam</a></i>(1). Note that it's currently only possible to read and write files saving history when the shell is interactive, i.e. it does not work from scripts.</p>
<p>The shell now supports the UTF-8 character set (and also others if supported by the operating system). This is (mostly) handled transparently by the shell, but the degree of support in terminal emulators is variable. There is some discussion of this in the shell FAQ, <b>https://www.zsh.org/FAQ/</b>. Note in particular that for combining characters to be handled the option <b>COMBINING_CHARS</b> needs to be set. Because the shell is now more sensitive to the definition of the character set, note that if you are upgrading from an older version of the shell you should ensure that the appropriate variable, either <b>LANG</b> (to affect all aspects of the shell's operation) or <b>LC_CTYPE</b> (to affect only the handling of character sets) is set to an appropriate value. This is true even if you are using a single-byte character set including extensions of ASCII such as <b>ISO-8859-1</b> or <b>ISO-8859-15</b>. See the description of <b>LC_CTYPE</b> in <i><a href="/docs/linux/man/1-zshparam/">zshparam</a></i>(1).</p> <h3>Completion</h3>
<p>Completion is a feature present in many shells. It allows the user to type only a part (usually the prefix) of a word and have the shell fill in the rest. The completion system in zsh is programmable. For example, the shell can be set to complete email addresses in arguments to the mail command from your <b>~/.abook/addressbook</b>; usernames, hostnames, and even remote paths in arguments to scp, and so on. Anything that can be written in or glued together with zsh can be the source of what the line editor offers as possible completions.</p>
<p>Zsh has two completion systems, an old, so called <b>compctl</b> completion (named after the builtin command that serves as its complete and only user interface), and a new one, referred to as <b>compsys</b>, organized as library of builtin and user-defined functions. The two systems differ in their interface for specifying the completion behavior. The new system is more customizable and is supplied with completions for many commonly used commands; it is therefore to be preferred.</p>
<p>The completion system must be enabled explicitly when the shell starts. For more information see <i><a href="/docs/linux/man/1-zshcompsys/">zshcompsys</a></i>(1).</p> <h3>Extending the line editor</h3>
<p>Apart from completion, the line editor is highly extensible by means of shell functions. Some useful functions are provided with the shell; they provide facilities such as:</p>

<dl> 
<dt><b>insert-composed-char</b></dt> 
<dd>composing characters not found on the keyboard</dd> 
<dt><b>match-words-by-style</b></dt> 
<dd>configuring what the line editor considers a word when moving or deleting by word</dd> 
<dt><b>history-beginning-search-backward-end</b>, etc.</dt> 
<dd>alternative ways of searching the shell history</dd> 
<dt><b>replace-string</b>, <b>replace-pattern</b></dt> 
<dd>functions for replacing strings or patterns globally in the command line</dd> 
<dt><b>edit-command-line</b></dt> 
<dd>edit the command line with an external editor.</dd>
</dl>
<p>See the section `ZLE Functions' in <i><a href="/docs/linux/man/1-zshcontrib/">zshcontrib</a></i>(1) for descriptions of these.</p> <h2>OPTIONS</h2>
<p>The shell has a large number of options for changing its behaviour. These cover all aspects of the shell; browsing the full documentation is the only good way to become acquainted with the many possibilities. See <i><a href="/docs/linux/man/1-zshoptions/">zshoptions</a></i>(1).</p> <h2>PATTERN MATCHING</h2>
<p>The shell has a rich set of patterns which are available for file matching (described in the documentation as `filename generation' and also known for historical reasons as `globbing') and for use when programming. These are described in the section `Filename Generation' in <i><a href="/docs/linux/man/1-zshexpn/">zshexpn</a></i>(1).</p>
<p>Of particular interest are the following patterns that are not commonly supported by other systems of pattern matching:</p>

<dl> 
<dt><b>**</b></dt> 
<dd>for matching over multiple directories</dd> 
<dt><b>|</b></dt> 
<dd>for matching either of two alternatives</dd> 
<dt><b>~</b>, <b>^</b></dt> 
<dd>the ability to exclude patterns from matching when the <b>EXTENDED_GLOB</b> option is set</dd> 
<dt><b>(</b><i>...</i><b>)</b></dt> 
<dd>glob qualifiers, included in parentheses at the end of the pattern, which select files by type (such as directories) or attribute (such as size).</dd>
</dl> <h2>GENERAL COMMENTS ON SYNTAX</h2>
<p>Although the syntax of zsh is in ways similar to the Korn shell, and therefore more remotely to the original UNIX shell, the Bourne shell, its default behaviour does not entirely correspond to those shells. General shell syntax is introduced in the section `Shell Grammar' in <i><a href="/docs/linux/man/1-zshmisc/">zshmisc</a></i>(1).</p>
<p>One commonly encountered difference is that variables substituted onto the command line are not split into words. See the description of the shell option <b>SH_WORD_SPLIT</b> in the section `Parameter Expansion' in <i><a href="/docs/linux/man/1-zshexpn/">zshexpn</a></i>(1). In zsh, you can either explicitly request the splitting (e.g. <b>${=foo}</b>) or use an array when you want a variable to expand to more than one word. See the section `Array Parameters' in <i><a href="/docs/linux/man/1-zshparam/">zshparam</a></i>(1).</p> <h2>PROGRAMMING</h2>
<p>The most convenient way of adding enhancements to the shell is typically by writing a shell function and arranging for it to be autoloaded. Functions are described in the section `Functions' in <i><a href="/docs/linux/man/1-zshmisc/">zshmisc</a></i>(1). Users changing from the C shell and its relatives should notice that aliases are less used in zsh as they don't perform argument substitution, only simple text replacement.</p>
<p>A few general functions, other than those for the line editor described above, are provided with the shell and are described in <i><a href="/docs/linux/man/1-zshcontrib/">zshcontrib</a></i>(1). Features include:</p>

<dl> 
<dt><b>promptinit</b></dt> 
<dd>a prompt theme system for changing prompts easily, see the section `Prompt Themes'  </dd> 
<dt><b>zsh-mime-setup</b></dt> 
<dd>a MIME-handling system which dispatches commands according to the suffix of a file as done by graphical file managers</dd> 
<dt><b>zcalc</b></dt> 
<dd>a calculator</dd> 
<dt><b>zargs</b></dt> 
<dd>a version of <b>xargs</b> that makes the <b>find</b> command redundant</dd> 
<dt><b>zmv</b></dt> 
<dd>a command for renaming files by means of shell patterns.</dd>
</dl>
