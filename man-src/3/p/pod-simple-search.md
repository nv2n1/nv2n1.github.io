---
title: "Pod::Simple::Search(3)"
name: "pod-simple-search"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-search/"
description: "Pod::Simple::Search – find POD documents in directory trees"
---

<p>Pod::Simple::Search – find POD documents in directory trees</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Simple::Search;
  my $name2path = Pod::Simple::Search-&gt;new-&gt;limit_glob('LWP::*')-&gt;survey;
  print "Looky see what I found: ",
    join(' ', sort keys %$name2path), "\n";
  print "LWPUA docs = ",
    Pod::Simple::Search-&gt;new-&gt;find('LWP::UserAgent') || "?",
    "\n";</code></pre><h2>DESCRIPTION</h2>
<p><b>Pod::Simple::Search</b> is a class that you use for running searches for Pod files. An object of this class has several attributes (mostly options for controlling search options), and some methods for searching based on those attributes.</p>
<p>The way to use this class is to make a new object of this class, set any options, and then call one of the search options (probably &quot;survey&quot; or &quot;find&quot;). The sections below discuss the syntaxes for doing all that.</p> <h2>CONSTRUCTOR</h2>
<p>This class provides the one constructor, called &quot;new&quot;. It takes no parameters:</p>

<pre>  use Pod::Simple::Search;
  my $search = Pod::Simple::Search-&gt;new;
</pre> <h2>ACCESSORS</h2>
<p>This class defines several methods for setting (and, occasionally, reading) the contents of an object. With two exceptions (discussed at the end of this section), these attributes are just for controlling the way searches are carried out.</p>
<p>Note that each of these return $self when you call them as &quot;$self-&gt;<i>whatever(value)</i>&quot;. That's so that you can chain together set-attribute calls like this:</p>

<pre>  my $name2path =
    Pod::Simple::Search-&gt;new
    -&gt; inc(0) -&gt; verbose(1) -&gt; callback(\&amp;blab)
    -&gt;survey(@there);
</pre>
<p>...which works exactly as if you'd done this:</p>

<pre>  my $search = Pod::Simple::Search-&gt;new;
  $search-&gt;inc(0);
  $search-&gt;verbose(1);
  $search-&gt;callback(\&amp;blab);
  my $name2path = $search-&gt;survey(@there);
</pre>
<dl> 
<dt>$search-&gt;inc( <i>true-or-false</i> );</dt> 
<dd>This attribute, if set to a true value, means that searches should implicitly add perl's <i>@INC</i><i></i> paths. This automatically considers paths specified in the &quot;PERL5LIB&quot; environment as this is prepended to <i></i><i>@INC</i><i></i> by the Perl interpreter itself. This attribute's default value is <b>TRUE</b>. If you want to search only specific directories, set $self-&gt;<b>inc</b>(0) before calling $inc-&gt;survey or $inc-&gt;find.</dd> 
<dt>$search-&gt;verbose( <i>nonnegative-number</i> );</dt> 
<dd>This attribute, if set to a nonzero positive value, will make searches output (via &quot;warn&quot;) notes about what they're doing as they do it. This option may be useful for debugging a pod-related module. This attribute's default value is zero, meaning that no &quot;warn&quot; messages are produced. (Setting verbose to 1 turns on some messages, and setting it to 2 turns on even more messages, i.e., makes the following search(es) even more verbose than 1 would make them.)</dd> 
<dt>$search-&gt;limit_glob( <i>some-glob-string</i> );</dt> 
<dd>This option means that you want to limit the results just to items whose podnames match the given glob/wildcard expression. For example, you might limit your search to just &quot;LWP::*&quot;, to search only for modules starting with &quot;LWP::*&quot; (but not including the module &quot;LWP&quot; itself); or you might limit your search to &quot;LW*&quot; to see only modules whose (full) names begin with &quot;LW&quot;; or you might search for &quot;*Find*&quot; to search for all modules with &quot;Find&quot; somewhere in their full name. (You can also use &quot;?&quot; in a glob expression; so &quot;DB?&quot; will match &quot;DBI&quot; and &quot;DBD&quot;.)</dd> 
<dt>$search-&gt;callback( <i>\&amp;some_routine</i> );</dt> 
<dd>This attribute means that every time this search sees a matching Pod file, it should call this callback routine. The routine is called with two parameters: the current file's filespec, and its pod name. (For example: &quot;(&quot;/etc/perljunk/File/Crunk.pm&quot;, &quot;File::Crunk&quot;)&quot; would be in @_.) <p>The callback routine's return value is not used for anything.</p> <p>This attribute's default value is false, meaning that no callback is called.</p> </dd> 
<dt>$search-&gt;laborious( <i>true-or-false</i> );</dt> 
<dd>Unless you set this attribute to a true value, Pod::Search will apply Perl-specific heuristics to find the correct module PODs quickly. This attribute's default value is false. You won't normally need to set this to true. <p>Specifically: Turning on this option will disable the heuristics for seeing only files with Perl-like extensions, omitting subdirectories that are numeric but do <i>not</i> match the current Perl interpreter's version ID, suppressing <i>site_perl</i> as a module hierarchy name, etc.</p> </dd> 
<dt>$search-&gt;recurse( <i>true-or-false</i> );</dt> 
<dd>Unless you set this attribute to a false value, Pod::Search will recurse into subdirectories of the search directories.</dd> 
<dt>$search-&gt;shadows( <i>true-or-false</i> );</dt> 
<dd>Unless you set this attribute to a true value, Pod::Simple::Search will consider only the first file of a given modulename as it looks thru the specified directories; that is, with this option off, if Pod::Simple::Search has seen a &quot;somepathdir/Foo/Bar.pm&quot; already in this search, then it won't bother looking at a &quot;somelaterpathdir/Foo/Bar.pm&quot; later on in that search, because that file is merely a &quot;shadow&quot;. But if you turn on &quot;$self-&gt;shadows(1)&quot;, then these &quot;shadow&quot; files are inspected too, and are noted in the pathname2podname return hash. <p>This attribute's default value is false; and normally you won't need to turn it on.</p> </dd> 
<dt>$search-&gt;is_case_insensitive( <i>true-or-false</i> );</dt> 
<dd>Pod::Simple::Search will by default internally make an assumption based on the underlying filesystem where the class file is found whether it is case insensitive or not. <p>If it is determined to be case insensitive, during <b>survey()</b> it may skip pod files/modules that happen to be equal to names it's already seen, ignoring case.</p> <p>However, it's possible to have distinct files in different directories that intentionally has the same name, just differing in case, that should be reported. Hence, you may force the behavior by setting this to true or false.</p> </dd> 
<dt>$search-&gt;limit_re( <i>some-regxp</i> );</dt> 
<dd>Setting this attribute (to a value that's a regexp) means that you want to limit the results just to items whose podnames match the given regexp. Normally this option is not needed, and the more efficient &quot;limit_glob&quot; attribute is used instead.</dd> 
<dt>$search-&gt;dir_prefix( <i>some-string-value</i> );</dt> 
<dd>Setting this attribute to a string value means that the searches should begin in the specified subdirectory name (like &quot;Pod&quot; or &quot;File::Find&quot;, also expressible as &quot;File/Find&quot;). For example, the search option &quot;$search-&gt;limit_glob(&quot;File::Find::R*&quot;)&quot; is the same as the combination of the search options &quot;$search-&gt;limit_re(&quot;^File::Find::R&quot;) -&gt; dir_prefix(&quot;File::Find&quot;)&quot;. <p>Normally you don't need to know about the &quot;dir_prefix&quot; option, but I include it in case it might prove useful for someone somewhere.</p> <p>(Implementationally, searching with limit_glob ends up setting limit_re and usually dir_prefix.)</p> </dd> 
<dt>$search-&gt;progress( <i>some-progress-object</i> );</dt> 
<dd>If you set a value for this attribute, the value is expected to be an object (probably of a class that you define) that has a &quot;reach&quot; method and a &quot;done&quot; method. This is meant for reporting progress during the search, if you don't want to use a simple callback. <p>Normally you don't need to know about the &quot;progress&quot; option, but I include it in case it might prove useful for someone somewhere.</p> <p>While a search is in progress, the progress object's &quot;reach&quot; and &quot;done&quot; methods are called like this:</p>  <pre>  # Every time a file is being scanned for pod:
  $progress-&gt;reach($count, &quot;Scanning $file&quot;);   ++$count;
  # And then at the end of the search:
  $progress-&gt;done(&quot;Noted $count Pod files total&quot;);
    </pre> <p>Internally, we often set this to an object of class Pod::Simple::Progress. That class is probably undocumented, but you may wish to look at its source.</p> </dd> 
<dt>$name2path = $self-&gt;name2path;</dt> 
<dd>This attribute is not a search parameter, but is used to report the result of &quot;survey&quot; method, as discussed in the next section.</dd> 
<dt>$path2name = $self-&gt;path2name;</dt> 
<dd>This attribute is not a search parameter, but is used to report the result of &quot;survey&quot; method, as discussed in the next section.</dd>
</dl> <h2>MAIN SEARCH METHODS</h2>
<p>Once you've actually set any options you want (if any), you can go ahead and use the following methods to search for Pod files in particular ways.</p> <h3>&quot;$search-&gt;survey( @directories )&quot;</h3>
<p>The method &quot;survey&quot; searches for POD documents in a given set of files and/or directories. This runs the search according to the various options set by the accessors above. (For example, if the &quot;inc&quot; attribute is on, as it is by default, then the perl @INC directories are implicitly added to the list of directories (if any) that you specify.)</p>
<p>The return value of &quot;survey&quot; is two hashes:</p>
<dl> 
<dt>&quot;name2path&quot;</dt> 
<dd>A hash that maps from each pod-name to the filespec (like &quot;Stuff::Thing&quot; =&gt; &quot;/whatever/plib/Stuff/Thing.pm&quot;)</dd> 
<dt>&quot;path2name&quot;</dt> 
<dd>A hash that maps from each Pod filespec to its pod-name (like &quot;/whatever/plib/Stuff/Thing.pm&quot; =&gt; &quot;Stuff::Thing&quot;)</dd>
</dl>
<p>Besides saving these hashes as the hashref attributes &quot;name2path&quot; and &quot;path2name&quot;, calling this function also returns these hashrefs. In list context, the return value of &quot;$search-&gt;survey&quot; is the list &quot;(\%name2path, \%path2name)&quot;. In scalar context, the return value is &quot;\%name2path&quot;. Or you can just call this in void context.</p>
<p>Regardless of calling context, calling &quot;survey&quot; saves its results in its &quot;name2path&quot; and &quot;path2name&quot; attributes.</p>
<p>E.g., when searching in <i>$HOME</i><i>/perl5lib</i>, the file <i></i><i>$HOME</i><i>/perl5lib/MyModule.pm</i> would get the POD name <i>MyModule</i>, whereas <i></i><i>$HOME</i><i>/perl5lib/Myclass/Subclass.pm</i> would be <i>Myclass::Subclass</i>. The name information can be used for POD translators.</p>
<p>Only text files containing at least one valid POD command are found.</p>
<p>In verbose mode, a warning is printed if shadows are found (i.e., more than one POD file with the same POD name is found, e.g. <i>CPAN.pm</i> in different directories). This usually indicates duplicate occurrences of modules in the <i>@INC</i><i></i> search path, which is occasionally inadvertent (but is often simply a case of a user's path dir having a more recent version than the system's general path dirs in general.)</p>
<p>The options to this argument is a list of either directories that are searched recursively, or files. (Usually you wouldn't specify files, but just dirs.) Or you can just specify an empty-list, as in $name2path; with the &quot;inc&quot; option on, as it is by default.</p>
<p>The POD names of files are the plain basenames with any Perl-like extension (.pm, .pl, .pod) stripped, and path separators replaced by &quot;::&quot;'s.</p>
<p>Calling Pod::Simple::Search-&gt;search(...) is short for Pod::Simple::Search-&gt;new-&gt;search(...). That is, a throwaway object with default attribute values is used.</p> <h3>&quot;$search-&gt;simplify_name( $str )&quot;</h3>
<p>The method <b>simplify_name</b> is equivalent to <b>basename</b>, but also strips Perl-like extensions (.pm, .pl, .pod) and extensions like <i>.bat</i>, <i>.cmd</i> on Win32 and OS/2, or <i>.com</i> on VMS, respectively.</p> <h3>&quot;$search-&gt;find( $pod )&quot;</h3> <h3>&quot;$search-&gt;find( $pod, @search_dirs )&quot;</h3>
<p>Returns the location of a Pod file, given a Pod/module/script name (like &quot;Foo::Bar&quot; or &quot;perlvar&quot; or &quot;perldoc&quot;), and an idea of what files/directories to look in. It searches according to the various options set by the accessors above. (For example, if the &quot;inc&quot; attribute is on, as it is by default, then the perl @INC directories are implicitly added to the list of directories (if any) that you specify.)</p>
<p>This returns the full path of the first occurrence to the file. Package names (eg 'A::B') are automatically converted to directory names in the selected directory. Additionally, '.pm', '.pl' and '.pod' are automatically appended to the search as required. (So, for example, under Unix, &quot;A::B&quot; is converted to &quot;somedir/A/B.pm&quot;, &quot;somedir/A/B.pod&quot;, or &quot;somedir/A/B.pl&quot;, as appropriate.)</p>
<p>If no such Pod file is found, this method returns undef.</p>
<p>If any of the given search directories contains a <i>pod/</i> subdirectory, then it is searched. (That's how we manage to find <i>perlfunc</i>, for example, which is usually in <i>pod/perlfunc</i> in most Perl dists.)</p>
<p>The &quot;verbose&quot; and &quot;inc&quot; attributes influence the behavior of this search; notably, &quot;inc&quot;, if true, adds @INC <i>and also</i> <i></i><i>$Config::Config</i><i>{'scriptdir'}</i> to the list of directories to search.</p>
<p>It is common to simply say &quot;$filename = Pod::Simple::Search-&gt; new -&gt;find(&quot;perlvar&quot;)&quot; so that just the @INC (well, and scriptdir) directories are searched. (This happens because the &quot;inc&quot; attribute is true by default.)</p>
<p>Calling Pod::Simple::Search-&gt;find(...) is short for Pod::Simple::Search-&gt;new-&gt;find(...). That is, a throwaway object with default attribute values is used.</p> <h3>&quot;$self-&gt;contains_pod( $file )&quot;</h3>
<p>Returns true if the supplied filename (not POD module) contains some Pod documentation.</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt; with code borrowed from Marek Rouchal's Pod::Find, which in turn heavily borrowed code from Nick Ing-Simmons' &quot;PodToHtml&quot;.</p>
<p>But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
