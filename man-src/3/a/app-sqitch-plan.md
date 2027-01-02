---
title: "App::Sqitch::Plan(3)"
name: "app-sqitch-plan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan/"
description: "App::Sqitch::Plan – Sqitch Deployment Plan"
---

<p>App::Sqitch::Plan - Sqitch Deployment Plan</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  while (my $change = $plan-&gt;next) {
      say "Deploy ", $change-&gt;format_name;
  }</code></pre><h2>Description</h2>
<p>App::Sqitch::Plan provides the interface for a Sqitch plan. It parses a plan file and provides an iteration interface for working with the plan.</p> <h2>Interface</h2> <h3>Constants</h3>
<p><i>&quot;SYNTAX_VERSION&quot;</i><i></i></p>
<p>Returns the current version of the Sqitch plan syntax. Used for the &quot;%sytax-version&quot; pragma.</p> <h3>Class Methods</h3>
<p><i>&quot;name_regex&quot;</i><i></i></p>

<pre>  die &quot;$this has no name&quot; unless $this =~ App::Sqitch::Plan-&gt;name_regex;
</pre>
<p>Returns a regular expression that matches names. Note that it is not anchored, so if you need to make sure that a string is a valid name and nothing else, you will need to anchor it yourself, like so:</p>

<pre>    my $name_re = App::Sqitch::Plan-&gt;name_regex;
    die &quot;$this is not a valid name&quot; if $this !~ /\A$name_re\z/;
</pre> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
</pre>
<p>Instantiates and returns a App::Sqitch::Plan object. Takes a single parameter: an App::Sqitch object.</p> <h3>Accessors</h3>
<p><i>&quot;sqitch&quot;</i><i></i></p>

<pre>  my $sqitch = $plan-&gt;sqitch;
</pre>
<p>Returns the App::Sqitch object that instantiated the plan.</p>
<p><i>&quot;target&quot;</i><i></i></p>

<pre>  my $target = $plan-&gt;target
</pre>
<p>Returns the App::Sqitch::Target passed to the constructor.</p>
<p><i>&quot;file&quot;</i><i></i></p>

<pre>  my $file = $plan-&gt;file;
</pre>
<p>The file name from which to read the plan.</p>
<p><i>&quot;position&quot;</i><i></i></p>
<p>Returns the current position of the iterator. This is an integer that's used as an index into plan. If next() has not been called, or if reset() has been called, the value will be -1, meaning it is outside of the plan. When &quot;next&quot; returns &quot;undef&quot;, the value will be the last index in the plan plus 1.</p>
<p><i>&quot;project&quot;</i><i></i></p>

<pre>  my $project = $plan-&gt;project;
</pre>
<p>Returns the name of the project as set via the %project pragma in the plan file.</p>
<p><i>&quot;uri&quot;</i><i></i></p>

<pre>  my $uri = $plan-&gt;uri;
</pre>
<p>Returns the URI for the project as set via the %uri pragma, which is optional. If it is not present, &quot;undef&quot; will be returned.</p>
<p><i>&quot;syntax_version&quot;</i><i></i></p>

<pre>  my $syntax_version = $plan-&gt;syntax_version;
</pre>
<p>Returns the plan syntax version, which is always the latest version.</p> <h3>Instance Methods</h3>
<p><i>&quot;index_of&quot;</i><i></i></p>

<pre>  my $index      = $plan-&gt;index_of('6c2f28d125aff1deea615f8de774599acf39a7a1');
  my $foo_index  = $plan-&gt;index_of('@foo');
  my $bar_index  = $plan-&gt;index_of('bar');
  my $bar1_index = $plan-&gt;index_of('bar@alpha')
  my $bar2_index = $plan-&gt;index_of('bar@HEAD');
</pre>
<p>Returns the index of the specified change. Returns &quot;undef&quot; if no such change exists. The argument may be any one of:</p>
<ul> <li>An ID  <pre>  my $index = $plan-&gt;index_of('6c2f28d125aff1deea615f8de774599acf39a7a1');
    </pre> <p>This is the SHA1 hash of a change or tag. Currently, the full 40-character hexed hash string must be specified.</p> </li> <li>A change name  <pre>  my $index = $plan-&gt;index_of('users_table');
    </pre> <p>The name of a change. Will throw an exception if the named change appears more than once in the list.</p> </li> <li>A tag name  <pre>  my $index = $plan-&gt;index_of('@beta1');
    </pre> <p>The name of a tag, including the leading &quot;@&quot;.</p> </li> <li>A tag-qualified change name  <pre>  my $index = $plan-&gt;index_of('users_table@beta1');
    </pre> <p>The named change as it was last seen in the list before the specified tag.</p> </li>
</ul>
<p><i>&quot;contains&quot;</i><i></i></p>

<pre>  say 'Yes!' if $plan-&gt;contains('6c2f28d125aff1deea615f8de774599acf39a7a1');
</pre>
<p>Like index_of(), but never throws an exception, and returns true if the plan contains the specified change, and false if it does not.</p>
<p><i>&quot;get&quot;</i><i></i></p>

<pre>  my $change = $plan-&gt;get('6c2f28d125aff1deea615f8de774599acf39a7a1');
  my $foo    = $plan-&gt;get('@foo');
  my $bar    = $plan-&gt;get('bar');
  my $bar1   = $plan-&gt;get('bar@alpha')
  my $bar2   = $plan-&gt;get('bar@HEAD');
</pre>
<p>Returns the change corresponding to the specified ID or name. The argument may be in any of the formats described for index_of().</p>
<p><i>&quot;find&quot;</i><i></i></p>

<pre>  my $change = $plan-&gt;find('6c2f28d125aff1deea615f8de774599acf39a7a1');
  my $foo    = $plan-&gt;find('@foo');
  my $bar    = $plan-&gt;find('bar');
  my $bar1   = $plan-&gt;find('bar@alpha')
  my $bar2   = $plan-&gt;find('bar@HEAD');
</pre>
<p>Finds the change corresponding to the specified ID or name. The argument may be in any of the formats described for index_of(). Unlike get(), find() will not throw an error if more than one change exists with the specified name, but will return the first instance.</p>
<p><i>&quot;first_index_of&quot;</i><i></i></p>

<pre>  my $index = $plan-&gt;first_index_of($change_name);
  my $index = $plan-&gt;first_index_of($change_name, $change_or_tag_name);
</pre>
<p>Returns the index of the first instance of the named change in the plan. If a second argument is passed, the index of the first instance of the change <i>after</i> the index of the second argument will be returned. This is useful for getting the index of a change as it was deployed after a particular tag, for example, to get the first index of the <i>foo</i> change since the @beta tag, do this:</p>

<pre>  my $index = $plan-&gt;first_index_of('foo', '@beta');
</pre>
<p>You can also specify the first instance of a change after another change, including such a change at the point of a tag:</p>

<pre>  my $index = $plan-&gt;first_index_of('foo', 'users_table@beta1');
</pre>
<p>The second argument must unambiguously refer to a single change in the plan. As such, it should usually be a tag name or tag-qualified change name. Returns &quot;undef&quot; if the change does not appear in the plan, or if it does not appear after the specified second argument change name.</p>
<p><i>&quot;last_tagged_change&quot;</i><i></i></p>

<pre>  my $change = $plan-&gt;last_tagged_change;
</pre>
<p>Returns the last tagged change object. Returns &quot;undef&quot; if no changes have been tagged.</p>
<p><i>&quot;change_at&quot;</i><i></i></p>

<pre>  my $change = $plan-&gt;change_at($index);
</pre>
<p>Returns the change at the specified index.</p>
<p><i>&quot;seek&quot;</i><i></i></p>

<pre>  $plan-&gt;seek('@foo');
  $plan-&gt;seek('bar');
</pre>
<p>Move the plan position to the specified change. Dies if the change cannot be found in the plan.</p>
<p><i>&quot;reset&quot;</i><i></i></p>

<pre>   $plan-&gt;reset;
</pre>
<p>Resets iteration. Same as &quot;$plan-&gt;position(-1)&quot;, but better.</p>
<p><i>&quot;next&quot;</i><i></i></p>

<pre>  while (my $change = $plan-&gt;next) {
      say &quot;Deploy &quot;, $change-&gt;format_name;
  }
</pre>
<p>Returns the next change in the plan. Returns &quot;undef&quot; if there are no more changes.</p>
<p><i>&quot;last&quot;</i><i></i></p>

<pre>  my $change = $plan-&gt;last;
</pre>
<p>Returns the last change in the plan. Does not change the current position.</p>
<p><i>&quot;current&quot;</i><i></i></p>

<pre>   my $change = $plan-&gt;current;
</pre>
<p>Returns the same change as was last returned by next(). Returns &quot;undef&quot; if next() has not been called or if the plan has been reset.</p>
<p><i>&quot;peek&quot;</i><i></i></p>

<pre>   my $change = $plan-&gt;peek;
</pre>
<p>Returns the next change in the plan without incrementing the iterator. Returns &quot;undef&quot; if there are no more changes beyond the current change.</p>
<p><i>&quot;changes&quot;</i><i></i></p>

<pre>  my @changes = $plan-&gt;changes;
</pre>
<p>Returns all of the changes in the plan. This constitutes the entire plan.</p>
<p><i>&quot;tags&quot;</i><i></i></p>

<pre>  my @tags = $plan-&gt;tags;
</pre>
<p>Returns all of the tags in the plan.</p>
<p><i>&quot;count&quot;</i><i></i></p>

<pre>  my $count = $plan-&gt;count;
</pre>
<p>Returns the number of changes in the plan.</p>
<p><i>&quot;lines&quot;</i><i></i></p>

<pre>  my @lines = $plan-&gt;lines;
</pre>
<p>Returns all of the lines in the plan. This includes all the changes, tags, pragmas, and blank lines.</p>
<p><i>&quot;do&quot;</i><i></i></p>

<pre>  $plan-&gt;do(sub { say $_[0]-&gt;name; return $_[0]; });
  $plan-&gt;do(sub { say $_-&gt;name;    return $_;    });
</pre>
<p>Pass a code reference to this method to execute it for each change in the plan. Each change will be stored in $_ before executing the code reference, and will also be passed as the sole argument. If next() has been called prior to the call to do(), then only the remaining changes in the iterator will passed to the code reference. Iteration terminates when the code reference returns false, so be sure to have it return a true value if you want it to iterate over every change.</p>
<p><i>&quot;search_changes&quot;</i><i></i></p>

<pre>  my $iter = $engine-&gt;search_changes( %params );
  while (my $change = $iter-&gt;()) {
      say '* $change-&gt;{event}ed $change-&gt;{change}&quot;;
  }
</pre>
<p>Searches the changes in the plan returns an iterator code reference with the results. If no parameters are provided, a list of all changes will be returned from the iterator in plan order. The supported parameters are:</p>
<dl> 
<dt>&quot;event&quot;</dt> 
<dd>An array of the type of event to search for. Allowed values are &quot;deploy&quot; and <br/> &quot;revert&quot;.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>Limit the results to changes with names matching the specified regular expression.</dd> 
<dt>&quot;planner&quot;</dt> 
<dd>Limit the changes to those added by planners matching the specified regular expression.</dd> 
<dt>&quot;limit&quot;</dt> 
<dd>Limit the number of changes to the specified number.</dd> 
<dt>&quot;offset&quot;</dt> 
<dd>Skip the specified number of events.</dd> 
<dt>&quot;direction&quot;</dt> 
<dd>Return the results in the specified order, which must be a value matching &quot;/^(:?a|de)sc/i&quot; for &quot;ascending&quot; or &quot;descending&quot;.</dd>
</dl>
<p><i>&quot;write_to&quot;</i><i></i></p>

<pre>  $plan-&gt;write_to($file);
  $plan-&gt;write_to($file, $from, $to);
</pre>
<p>Write the plan to the named file, including notes and white space from the original plan file. If &quot;from&quot; and/or $to are provided, the plan will be written only with the pragmas headers and the lines between those specified changes.</p>
<p><i>&quot;open_script&quot;</i><i></i></p>

<pre>  my $file_handle = $plan-&gt;open_script( $change-&gt;deploy_file );
</pre>
<p>Opens the script file passed to it and returns a file handle for reading. The script file must be encoded in UTF-8.</p>
<p><i>&quot;load&quot;</i><i></i></p>

<pre>  my $plan_data = $plan-&gt;load;
</pre>
<p>Loads the plan data. Called internally, not meant to be called directly, as it parses the plan file and deploy scripts every time it's called. If you want the all of the changes, call changes() instead. And if you want to load an alternate plan, use parse().</p>
<p><i>&quot;parse&quot;</i><i></i></p>

<pre>  $plan-&gt;parse($plan_data);
</pre>
<p>Load an alternate plan by passing the complete text of the plan. The text should be UTF-8 encoded. Useful for loading a plan from a different VCS branch, for example.</p>
<p><i>&quot;check_changes&quot;</i><i></i></p>

<pre>  @changes = $plan-&gt;check_changes( $project, @changes );
  @changes = $plan-&gt;check_changes( $project, { '@foo' =&gt; 1 }, @changes );
</pre>
<p>Checks a list of changes to validate their dependencies and returns them. If the second argument is a hash reference, its keys should be previously-seen change and tag names that can be assumed to be satisfied requirements for the succeeding changes.</p>
<p><i>&quot;tag&quot;</i><i></i></p>

<pre>  $plan-&gt;tag( name =&gt; 'whee' );
</pre>
<p>Tags a change in the plan. Exits with a fatal error if the tag already exists in the plan or if a change cannot be found to tag. The supported parameters are:</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>The tag name to use. Required.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The change to be tagged, specified as a supported change specification as described in sqitchchanges. Defaults to the last change in the plan.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>A brief note about the tag.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>The name of the user adding the tag to the plan. Defaults to the value of the &quot;user.name&quot; configuration variable.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>The email address of the user adding the tag to the plan. Defaults to the value of the &quot;user.email&quot; configuration variable.</dd>
</dl>
<p><i>&quot;add&quot;</i><i></i></p>

<pre>  $plan-&gt;add( name =&gt; 'whatevs' );
  $plan-&gt;add(
      name      =&gt; 'widgets',
      requires  =&gt; [qw(foo bar)],
      conflicts =&gt; [qw(dr_evil)],
  );
</pre>
<p>Adds a change to the plan. The supported parameters are the same as those passed to the App::Sqitch::Plan::Change constructor. Exits with a fatal error if the change already exists, or if the any of the dependencies are unknown.</p>
<p><i>&quot;rework&quot;</i><i></i></p>

<pre>  $plan-&gt;rework( 'whatevs' );
  $plan-&gt;rework( 'widgets', [qw(foo bar)], [qw(dr_evil)] );
</pre>
<p>Reworks an existing change. Said change must already exist in the plan and be tagged or have a tag following it or an exception will be thrown. The previous occurrence of the change will have the suffix of the most recent tag added to it, and a new tag instance will be added to the list.</p> <h2>Plan File</h2>
<p>A plan file describes the deployment changes to be run against a database, and is typically maintained using the &quot;add&quot; and &quot;rework&quot; commands. Its contents must be plain text encoded as UTF-8. Each line of a plan file may be one of four things:</p>
<ul> <li>A blank line. May include any amount of white space, which will be ignored.</li> <li>A Pragma <p>Begins with a &quot;%&quot;, followed by a pragma name, optionally followed by &quot;=&quot; and a value. Currently, the only pragma recognized by Sqitch is &quot;syntax-version&quot;.</p> </li> <li>A change. <p>A named change change as defined in sqitchchanges. A change may then also contain a space-delimited list of dependencies, which are the names of other changes or tags prefixed with a colon (&quot;:&quot;) for required changes or with an exclamation point (&quot;!&quot;) for conflicting changes.</p> <p>Changes with a leading &quot;-&quot; are slated to be reverted, while changes with no character or a leading &quot;+&quot; are to be deployed.</p> </li> <li>A tag. <p>A named deployment tag, generally corresponding to a release name. Begins with a &quot;@&quot;, followed by one or more non-blanks characters, excluding &quot;@&quot;, &quot;:&quot;, &quot;#&quot;, and blanks. The first and last characters must not be punctuation characters.</p> </li> <li>A note. <p>Begins with a &quot;#&quot; and goes to the end of the line. Preceding white space is ignored. May appear on a line after a pragma, change, or tag.</p> </li>
</ul>
<p>Here's an example of a plan file with a single deploy change and tag:</p>

<pre> %syntax-version=1.0.0
 +users_table
 @alpha
</pre>
<p>There may, of course, be any number of tags and changes. Here's an expansion:</p>

<pre> %syntax-version=1.0.0
 +users_table
 +insert_user
 +update_user
 +delete_user
 @root
 @alpha
</pre>
<p>Here we have four changes -- &quot;users_table&quot;, &quot;insert_user&quot;, &quot;update_user&quot;, and &quot;delete_user&quot; -- followed by two tags: &quot;@root&quot; and &quot;@alpha&quot;.</p>
<p>Most plans will have many changes and tags. Here's a longer example with three tagged deployment points, as well as a change that is deployed and later reverted:</p>

<pre> %syntax-version=1.0.0
 +users_table
 +insert_user
 +update_user
 +delete_user
 +dr_evil
 @root
 @alpha
 +widgets_table
 +list_widgets
 @beta
 -dr_evil
 +ftw
 @gamma
</pre>
<p>Using this plan, to deploy to the &quot;beta&quot; tag, all of the changes up to the &quot;@root&quot; and &quot;@alpha&quot; tags must be deployed, as must changes listed before the &quot;@beta&quot; tag. To then deploy to the &quot;@gamma&quot; tag, the &quot;dr_evil&quot; change must be reverted and the &quot;ftw&quot; change must be deployed. If you then choose to revert to &quot;@alpha&quot;, then the &quot;ftw&quot; change will be reverted, the &quot;dr_evil&quot; change re-deployed, and the &quot;@gamma&quot; tag removed; then &quot;list_widgets&quot; must be reverted and the associated &quot;@beta&quot; tag removed, then the &quot;widgets_table&quot; change must be reverted.</p>
<p>Changes can only be repeated if one or more tags intervene. This allows Sqitch to distinguish between them. An example:</p>

<pre> %syntax-version=1.0.0
 +users_table
 @alpha
 +add_widget
 +widgets_table
 @beta
 +add_user
 @gamma
 +widgets_created_at
 @delta
 +add_widget
</pre>
<p>Note that the &quot;add_widget&quot; change is repeated after the &quot;@beta&quot; tag, and at the end. Sqitch will notice the repetition when it parses this file, and allow it, because at least one tag &quot;@beta&quot; appears between the instances of &quot;add_widget&quot;. When deploying, Sqitch will fetch the instance of the deploy script as of the &quot;@delta&quot; tag and apply it as the first change, and then, when it gets to the last change, retrieve the current instance of the deploy script. How does it find such files? The first instances files will either be named <i>add_widget@delta.sql</i> or (soon) findable in the VCS history as of a VCS &quot;delta&quot; tag.</p> <h3>Grammar</h3>
<p>Here is the EBNF Grammar for the plan file:</p>

<pre>  plan-file    = { &lt;pragma&gt; | &lt;change-line&gt; | &lt;tag-line&gt; | &lt;note-line&gt; | &lt;blank-line&gt; }* ;
  blank-line   = [ &lt;blanks&gt; ] &lt;eol&gt;;
  note-line    = &lt;note&gt; ;
  change-line  = &lt;name&gt; [ &quot;[&quot; { &lt;requires&gt; | &lt;conflicts&gt; } &quot;]&quot; ] ( &lt;eol&gt; | &lt;note&gt; ) ;
  tag-line     = &lt;tag&gt; ( &lt;eol&gt; | &lt;note&gt; ) ;
  pragma       = &quot;%&quot; [ &lt;blanks&gt; ] &lt;name&gt; [ &lt;blanks&gt; ] = [ &lt;blanks&gt; ] &lt;value&gt; ( &lt;eol&gt; | &lt;note&gt; ) ;
  tag          = &quot;@&quot; &lt;name&gt; ;
  requires     = &lt;name&gt; ;
  conflicts    = &quot;!&quot; &lt;name&gt; ;
  name         = &lt;non-punct&gt; [ [ ? non-blank and not &quot;@&quot;, &quot;:&quot;, or &quot;#&quot; characters ? ] &lt;non-punct&gt; ] ;
  non-punct    = ? non-punctuation, non-blank character ? ;
  value        = ? non-EOL or &quot;#&quot; characters ?
  note         = [ &lt;blanks&gt; ] &quot;#&quot; [ &lt;string&gt; ] &lt;EOL&gt; ;
  eol          = [ &lt;blanks&gt; ] &lt;EOL&gt; ;
  blanks       = ? blank characters ? ;
  string       = ? non-EOL characters ? ;
</pre>
<p>And written as regular expressions:</p>

<pre>  my $eol          = qr/[[:blank:]]*$/
  my $note         = qr/(?:[[:blank:]]+)?[#].+$/;
  my $punct        = q{-!&quot;#$%&amp;'()*+,./:;&lt;=&gt;?@[\\]^`{|}~};
  my $name         = qr/[^$punct[:blank:]](?:(?:[^[:space:]:#@]+)?[^$punct[:blank:]])?/;
  my $tag          = qr/[@]$name/;
  my $requires     = qr/$name/;
  my conflicts     = qr/[!]$name/;
  my $tag_line     = qr/^$tag(?:$note|$eol)/;
  my $change_line  = qr/^$name(?:[[](?:$requires|$conflicts)+[]])?(?:$note|$eol)/;
  my $note_line    = qr/^$note/;
  my $pragma       = qr/^][[:blank:]]*[%][[:blank:]]*$name[[:blank:]]*=[[:blank:]].+?(?:$note|$eol)$/;
  my $blank_line   = qr/^$eol/;
  my $plan         = qr/(?:$pragma|$change_line|$tag_line|$note_line|$blank_line)+/ms;
</pre> <h2>See Also</h2>
<dl> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
