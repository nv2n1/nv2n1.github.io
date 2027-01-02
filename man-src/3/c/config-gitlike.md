---
title: "Config::GitLike(3)"
name: "config-gitlike"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-gitlike/"
description: "Config::GitLike – git-compatible config file parsing"
---

<p>Config::GitLike – git-compatible config file parsing</p> <h2>SYNOPSIS</h2>
<p>This module parses git-style config files, which look like this:</p><pre><code>    [core]
        repositoryformatversion = 0
        filemode = true
        bare = false
        logallrefupdates = true
    [remote "origin"]
        url = spang.cc:/srv/git/home.git
        fetch = +refs/heads/*:refs/remotes/origin/*
    [another-section "subsection"]
        key = test
        key = multiple values are OK
        emptyvalue =
        novalue</code></pre><p>Code that uses this config module might look like:</p><pre><code>    use Config::GitLike;
    # just load a specific file
    my $data = Config::GitLike-&gt;load_file("~/.fooconf");
    # or use the object interface to load /etc/config, ~/.config, and
    # `pwd`/.config
    my $c = Config::GitLike-&gt;new(confname =&gt; 'config');
    $c-&gt;get( key =&gt; 'section.name' );
    # make the return value a Perl true/false value
    $c-&gt;get( key =&gt; 'core.filemode', as =&gt; 'bool' );
    # replace the old value
    $c-&gt;set(
        key =&gt; 'section.name',
        value =&gt; 'val1',
        filename =&gt; '/home/user/.config',
    );
    # make this key have multiple values rather than replacing the
    # old value
    $c-&gt;set(
        key =&gt; 'section.name',
        value =&gt; 'val2',
        filename =&gt; '/home/user/.config',
        multiple =&gt; 1,
    );
    # replace all occurrences of the old value for section.name with a new one
    $c-&gt;set(
        key =&gt; 'section.name',
        value =&gt; 'val3',
        filename =&gt; '/home/user/.config',
        multiple =&gt; 1,
        replace_all =&gt; 1,
    );
    # make sure to reload the config files before reading if you've set
    # any variables!
    $c-&gt;load;
    # get only the value of 'section.name' that matches '2'
    $c-&gt;get( key =&gt; 'section.name', filter =&gt; '2' );
    $c-&gt;get_all( key =&gt; 'section.name' );
    # prefixing a search regexp with a ! negates it
    $c-&gt;get_regexp( key =&gt; '!na' );
    $c-&gt;rename_section(
        from =&gt; 'section',
        to =&gt; 'new-section',
        filename =&gt; '/home/user/.config'
    );
    $c-&gt;remove_section(
        section =&gt; 'section',
        filename =&gt; '/home/user/.config'
    );
    # unsets all instances of the given key
    $c-&gt;set( key =&gt; 'section.name', filename =&gt; '/home/user/.config' );
    my %config_vals = $config-&gt;dump;
    # string representation of config data
    my $str = $config-&gt;dump;
    # prints rather than returning
    $config-&gt;dump;</code></pre><h2>DESCRIPTION</h2>
<p>This module handles interaction with configuration files of the style used by the version control system Git. It can both parse and modify these files, as well as create entirely new ones.</p>
<p>You only need to know a few things about the configuration format in order to use this module. First, a configuration file is made up of key/value pairs. Every key must be contained in a section. Sections can have subsections, but they don't have to. For the purposes of setting and getting configuration variables, we join the section name, subsection name, and variable name together with dots to get a key name that looks like &quot;section.subsection.variable&quot;. These are the strings that you'll be passing in to &quot;key&quot; arguments.</p>
<p>Configuration files inherit from each other. By default, &quot;Config::GitLike&quot; loads data from a system-wide configuration file, a per-user configuration file, and a per-directory configuration file, but by subclassing and overriding methods you can obtain any combination of configuration files. By default, configuration files that don't exist are just skipped.</p>
<p>See &lt;http://www.kernel.org/pub/software/scm/git/docs/git-config.html#_configuration_file&gt; for details on the syntax of git configuration files. We won't waste pixels on the nitty gritty here.</p>
<p>While the behavior of a couple of this module's methods differ slightly from the &quot;git config&quot; equivalents, this module can read any config file written by git. The converse is usually true, but only if you don't take advantage of this module's increased permissiveness when it comes to key names. (See &quot;DIFFERENCES FROM GIT-CONFIG&quot; for details.)</p>
<p>This is an object-oriented module using Moo. All subroutines are object method calls.</p>
<p>A few methods have parameters that are always used for the same purpose:</p> <h3>Filenames</h3>
<p>All methods that change things in a configuration file require a filename to write to, via the &quot;filename&quot; parameter. Since a &quot;Config::GitLike&quot; object can be working with multiple config files that inherit from each other, we don't try to figure out which one to write to automatically and let you specify instead.</p> <h3>Casting</h3>
<p>All get and set methods can make sure the values they're returning or setting are valid values of a certain type: &quot;bool&quot;, &quot;int&quot;, &quot;num&quot;, or &quot;bool-or-int&quot; (or at least as close as Perl can get to having these types). Do this by passing one of these types in via the &quot;as&quot; parameter. The set method, if told to write bools, will always write &quot;true&quot; or &quot;false&quot; (not anything else that &quot;cast&quot; considers a valid bool).</p>
<p>Methods that are told to cast values will throw exceptions if the values they're trying to cast aren't valid values of the given type.</p>
<p>See the &quot;cast&quot; method documentation for more on what is considered valid for each type.</p> <h3>Filtering</h3>
<p>All get and set methods can filter what values they return via their &quot;filter&quot; parameter, which is expected to be a string that is a valid regex. If you want to filter items OUT instead of IN, you can prefix your regex with a ! and that will do the trick.</p>
<p>Now, on the the methods!</p> <h2>MAIN METHODS</h2>
<p>There are the methods you're likely to use the most.</p> <h3>new( confname =&gt; 'config', encoding =&gt; 'UTF-8' )</h3>
<p>Create a new configuration object with the base config name &quot;confname&quot;. If you are interested simply in loading one specific file, and not in automatically loading a global file, a per-user file, and a per-directory file, see &quot;load_file&quot;, below.</p>
<p>&quot;confname&quot; is used to construct the filenames that will be loaded; by default, these are &quot;/etc/confname&quot; (global configuration file), &quot;~/.confname&quot; (user configuration file), and &quot;&lt;Cwd&quot;/.confname&gt; (directory configuration file).</p>
<p>You can override these defaults by subclassing &quot;Config::GitLike&quot; and overriding the methods &quot;global_file&quot;, &quot;user_file&quot;, and &quot;dir_file&quot;. (See &quot;METHODS YOU MAY WISH TO OVERRIDE&quot; for details.)</p>
<p>If you wish to enforce only being able to read/write config files that git can read or write, pass in &quot;compatible =&gt; 1&quot; to this constructor. The default rules for some components of the config file are more permissive than git's (see &quot;DIFFERENCES FROM GIT-CONFIG&quot;).</p>
<p>If you know that your Git config files are encoded with a known character encoding, pass in &quot;encoding =&gt; $encoding&quot; to specify the name of the encoding. Config::GitLike will then properly serialize and deserialize the files with that encoding. Note that configutation files written with &quot;git config&quot; are usually, but are not required to be, in UTF-8.</p> <h3>confname</h3>
<p>The configuration filename that you passed in when you created the &quot;Config::GitLike&quot; object. You can change it if you want by passing in a new name (and then reloading via &quot;load&quot;).</p> <h3>load</h3>
<p>This method is usually called implicitly on the first &quot;get&quot;, &quot;get_all&quot;, &quot;get_regex&quot;, or &quot;dump&quot; call used, and is only necessary if you want to explicitly reload the data.</p>
<p>Load the global, local, and directory configuration file with the filename &quot;confname&quot;(if they exist). Configuration variables loaded later override those loaded earlier, so variables from the directory configuration file have the highest precedence.</p>
<p>Pass in an optional path, and it will be passed on to &quot;load_dirs&quot; (which loads the directory configuration file(s)).</p>
<p>Returns a hash copy of all loaded configuration data stored in the module after the files have been loaded, or a hashref to this hash in scalar context.</p> <h3>config_files</h3>
<p>An array reference containing the absolute filenames of all config files that are currently loaded, in the order they were loaded.</p> <h3>get</h3>
<p>Parameters:</p>

<pre>    key =&gt; 'sect.subsect.key'
    as =&gt; 'int'
    human =&gt; 1
    filter =&gt; '!foo'
</pre>
<p>Return the config value associated with &quot;key&quot; cast as an &quot;as&quot;.</p>
<p>The &quot;key&quot; option is required (will return undef if unspecified); the &quot;as&quot; amd &quot;human&quot; options are not (see cast for their meaning). Sections and subsections are specified in the key by separating them from the key name with a &quot;.&quot; character. Sections, subsections, and keys may all be quoted (double or single quotes).</p>
<p>If &quot;key&quot; doesn't exist in the config, or has no values which match the filter, undef is returned. Dies with the exception &quot;Multiple values&quot; if the given key has more than one value associated with it which match the filter. (Use &quot;get_all&quot; to retrieve multiple values.)</p>
<p>Calls &quot;load&quot; if it hasn't been done already. Note that if you've run any &quot;set&quot; calls to the loaded configuration files since the last time they were loaded, you MUST call &quot;load&quot; again before getting, or the returned configuration data may not match the configuration variables on-disk.</p> <h3>get_all</h3>
<p>Parameters:</p>

<pre>    key =&gt; 'section.sub'
    as =&gt; 'int'
    human =&gt; 1
    filter =&gt; 'regex'
</pre>
<p>Like &quot;get&quot; but does not fail if the number of values for the key is not exactly one.</p>
<p>Returns a list of values (or an arrayref in scalar context).</p> <h3>get_regexp</h3>
<p>Parameters:</p>

<pre>    key =&gt; 'regex'
    as =&gt; 'bool'
    human =&gt; 1
    filter =&gt; 'regex'
</pre>
<p>Similar to &quot;get_all&quot; but searches for values based on a key regex.</p>
<p>Returns a hash of name/value pairs (or a hashref in scalar context).</p> <h3>dump</h3>
<p>In scalar context, return a string containing all configuration data, sorted in ASCII order, in the form:</p>

<pre>    section.key=value
    section2.key=value
</pre>
<p>If called in void context, this string is printed instead.</p>
<p>In list context, returns a hash containing all the configuration data.</p> <h3>set</h3>
<p>Parameters:</p>

<pre>    key =&gt; 'section.name'
    value =&gt; 'bar'
    filename =&gt; File::Spec-&gt;catfile(qw/home user/, '.'.$config-&gt;confname)
    filter =&gt; 'regex'
    as =&gt; 'bool'
    multiple =&gt; 1
    replace_all =&gt; 1
</pre>
<p>Set the key &quot;foo&quot; in the configuration section &quot;section&quot; to the value &quot;bar&quot; in the given filename.</p>
<p>Replace &quot;key&quot;'s value if &quot;key&quot; already exists.</p>
<p>To unset a key, pass in &quot;key&quot; but not &quot;value&quot;.</p>
<p>Returns true on success.</p>
<p>If you need to have a . character in your variable name, you can surround the name with quotes (single or double): &quot;key =&amp;gt 'section.&quot;foo.bar.com&quot;'&quot; Don't do this unless you really have to.</p>
<p><i>multiple values</i></p>
<p>By default, set will replace the old value rather than giving a key multiple values. To override this, pass in &quot;multiple =&gt; 1&quot;. If you want to replace all instances of a multiple-valued key with a new value, you need to pass in &quot;replace_all =&gt; 1&quot; as well.</p> <h3>group_set( $filename, $array_ref )</h3>
<p>Same as &quot;set&quot;, but set a group of variables at the same time without writing to disk separately for each.</p>
<p>$array_ref contains a list of hash references which are essentially hashes of arguments to &quot;set&quot;, excluding the $filename argument since that is specified separately and the same file is used for all variables to be set at once.</p> <h3>rename_section</h3>
<p>Parameters:</p>

<pre>    from =&gt; 'name.subname'
    to =&gt; 'new.subname'
    filename =&gt; '/file/to/edit'
</pre>
<p>Rename the section existing in &quot;filename&quot; given by &quot;from&quot; to the section given by &quot;to&quot;.</p>
<p>Throws an exception &quot;No such section&quot; if the section in &quot;from&quot; doesn't exist in &quot;filename&quot;.</p>
<p>If no value is given for &quot;to&quot;, the section is removed instead of renamed.</p>
<p>Returns true on success, false if &quot;filename&quot; didn't exist and thus the rename did nothing.</p> <h3>remove_section</h3>
<p>Parameters:</p>

<pre>    section =&gt; 'section.subsection'
    filename =&gt; '/file/to/edit'
</pre>
<p>Just a convenience wrapper around &quot;rename_section&quot; for readability's sake. Removes the given section (which you can do by renaming to nothing as well).</p> <h3>add_comment</h3>
<p>Parameters:</p>

<pre>     comment   =&gt; &quot;Begin editing here\n and then stop&quot;,
     filename  =&gt; '/file/to/edit'
     indented  =&gt; 1,
     semicolon =&gt; 0,
</pre>
<p>Add a comment to the specified configuration file. The &quot;comment&quot; and &quot;filename&quot; parameters are required. Comments will be added to the file with &quot;# &quot; at the begnning of each line of the comment. Pass a true value to &quot;semicolon&quot; if you'd rather they start with &quot;; &quot;. If your comments are indented with leading white space, and you want that white space to appear in front of the comment character, rather than after, pass a true value to &quot;indented&quot;.</p> <h3>cascade( $bool )</h3>
<p>Gets or sets if only the <b>deepest</b> configuration file in a directory tree is loaded, or if all of them are loaded, shallowest to deepest. Alternately, &quot;cascade =&gt; 1&quot; can be passed to &quot;new&quot;.</p> <h3>origins</h3>
<p>Returns a hash mapping each config key with the file it was loaded from.</p> <h2>METHODS YOU MAY WISH TO OVERRIDE</h2>
<p>If your application's configuration layout is different from the default, e.g. if its home directory config files are in a directory within the home directory (like &quot;~/.git/config&quot;) instead of just dot-prefixed, override these methods to return the right directory names. For fancier things like altering precedence, you'll need to override &quot;load&quot; as well.</p> <h3>dir_file</h3>
<p>Return a string containing the path to a configuration file with the name &quot;confname&quot; in a directory. Called with no arguments, returns the path for a generic directory; if called with a directory as an argument, returns the path for <i>that</i> directory.</p> <h3>global_file</h3>
<p>Return the string &quot;/etc/confname&quot;, the absolute name of the system-wide configuration file with name &quot;confname&quot;.</p> <h3>user_file</h3>
<p>Return a string containing the path to a configuration file in the current user's home directory with filename &quot;confname&quot;.</p> <h3>load_dirs</h3>
<p>Parameters:</p>

<pre>    '/path/to/look/in/'
</pre>
<p>Load the configuration file with the filename &quot;dir_file&quot; in the current working directory into the memory or, if there is no config matching &quot;dir_file&quot; in the current working directory, walk up the directory tree until one is found. (No error is thrown if none is found.) If an optional path is passed in, that directory will be used as the base directory instead of the working directory.</p>
<p>You'll want to use &quot;load_file&quot; to load config files from your overridden version of this subroutine.</p>
<p>Returns nothing of note.</p> <h2>OTHER METHODS</h2>
<p>These are mostly used internally in other methods, but could be useful anyway.</p> <h3>load_global</h3>
<p>If a global configuration file with the absolute name given by &quot;global_file&quot; exists, load its configuration variables into memory.</p>
<p>Returns the current contents of all the loaded configuration variables after the file has been loaded, or undef if no global config file is found.</p> <h3>load_user</h3>
<p>If a configuration file with the absolute name given by &quot;user_file&quot; exists, load its config variables into memory.</p>
<p>Returns the current contents of all the loaded configuration variables after the file has been loaded, or undef if no user config file is found.</p> <h3>load_file( $filename )</h3>
<p>Takes a string containing the path to a file, opens it if it exists, loads its config variables into memory, and returns the currently loaded config variables (a hashref).</p>
<p>This method can also be called as a class method, which will die if the file cannot be read. If called as an instance method, returns undef on failure.</p>
<p>This method may also be passed additional key-value parameters which control how the file is loaded:</p>
<dl> 
<dt>silent</dt> 
<dd>Defaults to off; if set, merely returns instead of die'ing if the file cannot be found or read.</dd> 
<dt>includes</dt> 
<dd>Defaults to on; if passed a false value, ignores the &quot;include&quot; directive.</dd> 
<dt>force</dt> 
<dd>Defaults to off; if set, will re-load a file even if it was previously loaded.</dd>
</dl> <h3>parse_content</h3>
<p>Parameters:</p>

<pre>    content =&gt; 'str'
    callback =&gt; sub {}
    error =&gt; sub {}
</pre>
<p>Parses the given content and runs callbacks as it finds valid information.</p>
<p>Returns undef on success and &quot;error($content)&quot; (the original content) on failure.</p>
<p>&quot;callback&quot; is called like:</p>

<pre>    callback(section =&gt; $str, offset =&gt; $num, length =&gt; $num, name =&gt; $str, value =&gt; $str)
</pre>
<p>&quot;name&quot; and &quot;value&quot; may be omitted if the callback is not being called on a key/value pair, or if it is being called on a key with no value.</p>
<p>&quot;error&quot; is called like:</p>

<pre>    error( content =&gt; $content, offset =&gt; $offset )
</pre>
<p>Where &quot;offset&quot; is the point in the content where the parse error occurred.</p>
<p>If you need to use this method, you might be interested in &quot;error_callback&quot; as well.</p> <h3>error_callback</h3>
<p>Parameters:</p>

<pre>    content =&gt; 'str'
    offset =&gt; 45
    filename =&gt; '/foo/bar/.baz'
</pre>
<p>Made especially for passing to &quot;parse_content&quot;, passed through the &quot;error&quot; parameter like this:</p>

<pre>    error =&gt; sub {
        error_callback( @_, filename =&gt; '/file/you/were/parsing' )
    }
</pre>
<p>It's used internally wherever &quot;parse_content&quot; is used and will throw an exception with a useful message detailing the line number, position on the line, and contents of the bad line; if you find the need to use &quot;parse_content&quot; elsewhere, you may find it useful as well.</p> <h3>include ( $name )</h3>
<p>When reading configuration files, Git versions 1.7.10 and later parse the &quot;include.path&quot; key as a directive to include an additional configuration file. This option controls the equivalent behavior; setting it to a false value will disable inclusion, and any true value will be taken as the name of the configuration parameter which controls inclusion. Defaults to &quot;include.path&quot;, as Git does.</p> <h3>set_multiple( $name )</h3>
<p>Mark the key string $name as containing multiple values.</p>
<p>Returns nothing.</p> <h3>is_multiple( $name )</h3>
<p>Return a true value if the key string $name contains multiple values; false otherwise.</p> <h3>define</h3>
<p>Parameters:</p>

<pre>    section =&gt; 'str'
    name =&gt; 'str'
    value =&gt; 'str'
</pre>
<p>Given a section, a key name, and a value, store this information in memory in the config object.</p>
<p>Returns the value that was just defined on success, or undef if no name and section were given and thus the key cannot be defined.</p> <h3>cast</h3>
<p>Parameters:</p>

<pre>    value =&gt; 'foo'
    as =&gt; 'int'
    human =&gt; 1
</pre>
<p>Return &quot;value&quot; cast into the type specified by &quot;as&quot;.</p>
<p>Valid values for &quot;as&quot; are &quot;bool&quot;, &quot;int&quot;, &quot;num&quot;, or &quot;bool-or-num&quot;. For &quot;bool&quot;, &quot;true&quot;, &quot;yes&quot;, &quot;on&quot;, 1, and undef are translated into a true value (for Perl); anything else is false. Specifying a true value for the &quot;human&quot; argument will get you a human-readable 'true' or 'false' rather than a value that plays along with Perl's definition of truthiness (0 or 1).</p>
<p>For &quot;int&quot;s and &quot;num&quot;s, if &quot;value&quot; ends in &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;, it will be multiplied by 1024, 1048576, and 1073741824, respectively, before being returned. &quot;int&quot;s are truncated after being multiplied, if they have a decimal portion.</p>
<p>&quot;bool-or-int&quot;, as you might have guessed, gives you either a bool or an int depending on which one applies.</p>
<p>If &quot;as&quot; is unspecified, &quot;value&quot; is returned unchanged.</p> <h3>format_section</h3>
<p>Parameters:</p>

<pre>    section =&gt; 'section.subsection'
    base =&gt; 1
</pre>
<p>Return a string containing the section/subsection header, formatted as it should appear in a config file. If &quot;bare&quot; is true, the returned value is not followed be a newline.</p> <h3>format_definition</h3>
<p>Parameters:</p>

<pre>    key =&gt; 'str'
    value =&gt; 'str'
    bare =&gt; 1
</pre>
<p>Return a string containing the key/value pair as they should be printed in the config file. If &quot;bare&quot; is true, the returned value is not tab-indented nor followed by a newline.</p> <h3>canonical_case( $name )</h3>
<p>Given a full key name, returns the canonical name of the key; this is the key with the section and name lower-cased; the subsection is left as-is.</p> <h3>original_key( $name )</h3>
<p>Given a full key name, returns the key as it was last loaded from the file, retaining what ever upper/lower case was used. Note that for multiple-valued keys, this returns an array reference of key names, as each definition may have been provided in a different choice of case.</p> <h2>DIFFERENCES FROM GIT-CONFIG</h2>
<p>This module does the following things differently from git-config:</p>
<p>We are much more permissive about valid key names and section names. For variables, instead of limiting variable names to alphanumeric characters and -, we allow any characters except for = and newlines, including spaces as long as they are not leading or trailing, and . as long as the key name is quoted. For sections, any characters but whitespace, [], and &quot; are allowed. You can enforce reading/writing only git-compatible variable names and section headers by passing &quot;compatible =&gt; 1&quot; to the constructor.</p>
<p>When replacing variable values and renaming sections, we merely use a substring replacement rather than writing out new lines formatted in the default manner for new lines. Git's replacement/renaming (as of 1.6.3.2) is currently buggy and loses trailing comments and variables that are defined on the same line as a section being renamed. Our method preserves original formatting and surrounding information.</p>
<p>We also allow the 'num' type for casting, since in many cases we might want to be more lenient on numbers.</p>
<p>We truncate decimal numbers that are cast to &quot;int&quot;s, whereas Git just rejects them.</p>
<p>We don't support NUL-terminating output (the --null flag to git-config). Who needs it?</p>
<p>Git only supports reading UNIX- and DOS-style newlines (&quot;\n&quot; and &quot;\r\n&quot;), and always uses &quot;\n&quot; when modifying files. We also support reading Mac-style newlines (&quot;\r&quot;), and write updates to files using the same newlines as they were read with.</p> <h2>BUGS</h2>
<p>If you find any bugs in this module, report them at:</p>

<pre>  http://rt.cpan.org/
</pre>
<p>Include the version of the module you're using and any relevant problematic configuration files or code snippets.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.kernel.org/pub/software/scm/git/docs/git-config.html#_configuration_file&gt;, Config::GitLike::Git, &lt;http://syncwith.us/&gt; (&quot;Config::GitLike&quot; is used in Prophet/SD and provides a working example)</p> <h2>LICENSE</h2>
<p>This program is free software; you may modify and/or redistribute it under the same terms as Perl itself.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Best Practical Solutions, LLC</p> <h2>AUTHORS</h2>
<p>Alex Vandiver &lt;alexmv@bestpractical.com&gt;, Christine Spang &lt;spang@bestpractical.com&gt;</p>
