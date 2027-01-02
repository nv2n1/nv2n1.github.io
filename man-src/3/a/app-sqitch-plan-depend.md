---
title: "App::Sqitch::Plan::Depend(3)"
name: "app-sqitch-plan-depend"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-depend/"
description: "App::Sqitch::Plan::Depend – Sqitch dependency specification"
---

<p>App::Sqitch::Plan::Depend - Sqitch dependency specification</p> <h2>Synopsis</h2>
<pre><code>  my $depend = App::Sqitch::Plan::Depend-&gt;new(
        plan =&gt; $plan,
        App::Sqitch::Plan::Depend-&gt;parse('!proj:change@tag')
  );</code></pre><h2>Description</h2>
<p>An App::Sqitch::Plan::Line represents a single dependency from the dependency list for a planned change. Is is constructed by App::Sqitch::Plan and included in App::Sqitch::Plan::Change objects &quot;conflicts&quot; and &quot;requires&quot; attributes.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $depend = App::Sqitch::Plan::Depend-&gt;new(%params);
</pre>
<p>Instantiates and returns a App::Sqitch::Plan::Line object. Parameters:</p>
<dl> 
<dt>&quot;plan&quot;</dt> 
<dd>The plan with which the dependency is associated. Required.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>Name of the project. Required.</dd> 
<dt>&quot;conflicts&quot;</dt> 
<dd>Boolean to indicate whether the dependency is a conflicting dependency.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The name of the change.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>The name of the tag claimed as the dependency.</dd> 
<dt>&quot;id&quot;</dt> 
<dd>The ID of a change. Mutually exclusive with &quot;change&quot; and &quot;tag&quot;.</dd>
</dl>
<p><i>&quot;parse&quot;</i><i></i></p>

<pre>  my %params = App::Sqitch::Plan::Depend-&gt;parse($string);
</pre>
<p>Parses a dependency specification as extracted from a plan and returns a hash reference of parameters suitable for passing to new(). Returns &quot;undef&quot; if the string is not a properly-formatted dependency.</p> <h3>Accessors</h3>
<p><i>&quot;plan&quot;</i><i></i></p>

<pre>  my $plan = $depend-&gt;plan;
</pre>
<p>Returns the App::Sqitch::Plan object with which the dependency specification is associated.</p>
<p><i>&quot;conflicts&quot;</i><i></i></p>

<pre>  say $depend-&gt;as_string, ' conflicts' if $depend-&gt;conflicts;
</pre>
<p>Returns true if the dependency is a conflicting dependency, and false if it is not (in which case it is a required dependency).</p>
<p><i>&quot;required&quot;</i><i></i></p>

<pre>  say $depend-&gt;as_string, ' required' if $depend-&gt;required;
</pre>
<p>Returns true if the dependency is a required, and false if it is not (in which case it is a conflicting dependency).</p>
<p><i>&quot;type&quot;</i><i></i></p>

<pre>  say $depend-&gt;type;
</pre>
<p>Returns a string indicating the type of dependency, either &quot;require&quot; or &quot;conflict&quot;.</p>
<p><i>&quot;project&quot;</i><i></i></p>

<pre>  my $proj = $depend-&gt;project;
</pre>
<p>Returns the name of the project with which the dependency is associated.</p>
<p><i>&quot;got_project&quot;</i><i></i></p>
<p>Returns true if the &quot;project&quot; parameter was passed to the constructor with a defined value, and false if it was not passed to the constructor.</p>
<p><i>&quot;change&quot;</i><i></i></p>

<pre>  my $change = $depend-&gt;change;
</pre>
<p>Returns the name of the change, if any. If &quot;undef&quot; is returned, the dependency is a tag-only dependency.</p>
<p><i>&quot;tag&quot;</i><i></i></p>

<pre>  my $tag = $depend-&gt;tag;
</pre>
<p>Returns the name of the tag, if any. If &quot;undef&quot; is returned, the dependency is a change-only dependency.</p>
<p><i>&quot;id&quot;</i><i></i></p>
<p>Returns the ID of the change if the dependency was specified as an ID, or if the dependency is a local dependency.</p>
<p><i>&quot;got_id&quot;</i><i></i></p>
<p>Returns true if the &quot;id&quot; parameter was passed to the constructor with a defined value, and false if it was not passed to the constructor.</p>
<p><i>&quot;resolved_id&quot;</i><i></i></p>
<p>Change ID used by the engine when deploying a change. That is, if the dependency is in the database, it will be assigned this ID from the database. If it is not in the database, &quot;resolved_id&quot; will be undef.</p>
<p><i>&quot;is_external&quot;</i><i></i></p>
<p>Returns true if the dependency references a change external to the current project, and false if it is part of the current project.</p>
<p><i>&quot;is_internal&quot;</i><i></i></p>
<p>The opposite of is_external(): returns true if the dependency is in the internal (current) project, and false if not.</p> <h3>Instance Methods</h3>
<p><i>&quot;key_name&quot;</i><i></i></p>
<p>Returns the key name of the dependency, with the change name and/or tag, properly formatted for passing to the find() method of App::Sqitch::Plan. If the dependency was specified as an ID, rather than a change or tag, then the ID will be returned.</p>
<p><i>&quot;as_string&quot;</i><i></i></p>
<p>Returns the project-qualified key name. That is, if there is a project name, it returns a string with the project name, a colon, and the key name. If there is no project name, the key name is returned.</p>
<p><i>&quot;as_plan_string&quot;</i><i></i></p>

<pre>  my $string = $depend-&gt;as_string;
</pre>
<p>Returns the full stringification of the dependency, suitable for output to a plan file. That is, the same as &quot;as_string&quot; unless &quot;conflicts&quot; returns true, in which case it is prepended with &quot;!&quot;.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Plan</dt> 
<dd>Class representing a plan.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
