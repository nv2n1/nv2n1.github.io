---
title: "App::Sqitch::Plan::ChangeList(3)"
name: "app-sqitch-plan-changelist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-changelist/"
description: "App::Sqitch::Plan::ChangeList – Sqitch deployment plan change list"
---

<p>App::Sqitch::Plan::ChangeList - Sqitch deployment plan change list</p> <h2>Synopsis</h2>
<pre><code>  my $list = App::Sqitch::Plan::ChangeList-&gt;new(
      $add_roles,
      $add_users,
      $insert_user,
      $insert_user2,
  );
  my @changes = $list-&gt;changes;
  my $add_users = $list-&gt;change_at(1);
  my $add_users = $list-&gt;get('add_users');
  my $insert_user1 = $list-&gt;get('insert_user@alpha');
  my $insert_user2 = $list-&gt;get('insert_user');</code></pre><h2>Description</h2>
<p>This module is used internally by App::Sqitch::Plan to manage plan changes. It's modeled on Array::AsHash and Hash::MultiValue, but makes allowances for finding changes relative to tags.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $plan = App::Sqitch::Plan::ChangeList-&gt;new( @changes );
</pre>
<p>Instantiates and returns a App::Sqitch::Plan::ChangeList object with the list of changes. Each change should be a App::Sqitch::Plan::Change object. Order will be preserved but the location of each change will be indexed by its name and ID, as well as the names and IDs of any associated tags.</p> <h3>Instance Methods</h3>
<p><i>&quot;count&quot;</i><i></i></p>

<pre>  my $count = $changelist-&gt;count;
</pre>
<p>Returns the number of changes in the list.</p>
<p><i>&quot;changes&quot;</i><i></i></p>

<pre>  my @changes = $changelist-&gt;changes;
</pre>
<p>Returns all of the changes in the list.</p>
<p><i>&quot;tags&quot;</i><i></i></p>

<pre>  my @tags = $changelist-&gt;tags;
</pre>
<p>Returns all of the tags associated with changes in the list.</p>
<p><i>&quot;items&quot;</i><i></i></p>

<pre>  my @changes = $changelist-&gt;items;
</pre>
<p>An alias for &quot;changes&quot;.</p>
<p><i>&quot;change_at&quot;</i><i></i></p>

<pre>  my $change = $change_list-&gt;change_at(10);
</pre>
<p>Returns the change at the specified index.</p>
<p><i>&quot;index_of&quot;</i><i></i></p>

<pre>  my $index = $changelist-&gt;index_of($change_id);
  my $index = $changelist-&gt;index_of($change_name);
</pre>
<p>Returns the index of the change with the specified ID or name. The value passed may be one of these forms:</p>
<ul> <li>An ID  <pre>  my $index = $changelist-&gt;index_of('6c2f28d125aff1deea615f8de774599acf39a7a1');
    </pre> <p>This is the SHA1 ID of a change or tag. Currently, the full 40-character hexed hash string must be specified.</p> </li> <li>A change name  <pre>  my $index = $changelist-&gt;index_of('users_table');
    </pre> <p>The name of a change. Will throw an exception if the more than one change in the list goes by that name.</p> </li> <li>A tag name  <pre>  my $index = $changelist-&gt;index_of('@beta1');
    </pre> <p>The name of a tag, including the leading &quot;@&quot;.</p> </li> <li>A tag-qualified change name  <pre>  my $index = $changelist-&gt;index_of('users_table@beta1');
    </pre> <p>The named change as it was last seen in the list before the specified tag.</p> </li>
</ul>
<p><i>&quot;first_index_of&quot;</i><i></i></p>

<pre>  my $index = $changelist-&gt;first_index_of($change_name);
  my $index = $changelist-&gt;first_index_of($change_name, $name);
</pre>
<p>Returns the index of the first instance of the named change in the list. If a second argument is passed, the index of the first instance of the change <i>after</i> the index of the second argument will be returned. This is useful for getting the index of a change as it was deployed after a particular tag, for example:</p>

<pre>  my $index = $changelist-&gt;first_index_of('foo', '@beta');
  my $index = $changelist-&gt;first_index_of('foo', 'users_table@beta1');
</pre>
<p>The second argument must unambiguously refer to a single change in the list. As such, it should usually be a tag name or tag-qualified change name. Returns &quot;undef&quot; if the change does not appear in the list, or if it does not appear after the specified second argument change name.</p>
<p><i>&quot;last_change&quot;</i><i></i></p>

<pre>  my $change = $changelist-&gt;last_change;
</pre>
<p>Returns the last change to be appear in the list. Returns &quot;undef&quot; if the list contains no changes.</p>
<p><i>&quot;last_tagged_change&quot;</i><i></i></p>

<pre>  my $change = $changelist-&gt;last_tagged_change;
</pre>
<p>Returns the last tagged change in the list. Returns &quot;undef&quot; if the list contains no tagged changes.</p>
<p><i>&quot;index_of_last_tagged&quot;</i><i></i></p>

<pre>  my $index = $changelist-&gt;index_of_last_tagged;
</pre>
<p>Returns the index of the last tagged change in the list. Returns &quot;undef&quot; if the list contains no tags.</p>
<p><i>&quot;get&quot;</i><i></i></p>

<pre>  my $change = $changelist-&gt;get($id);
  my $change = $changelist-&gt;get($change_name);
  my $change = $changelist-&gt;get($tag_name);
</pre>
<p>Returns the change for the specified ID or name. The name may be specified as described for index_of(). An exception will be thrown if more than one change goes by a specified name. As such, it is best to specify it as unambiguously as possible: as a tag name, a tag-qualified change name, or an ID.</p>
<p><i>&quot;contains&quot;</i><i></i></p>

<pre>  say 'Yes!' if $plan-&gt;contains('6c2f28d125aff1deea615f8de774599acf39a7a1');
</pre>
<p>Like index_of(), but never throws an exception, and returns true if the plan contains the specified change, and false if it does not.</p>
<p><i>&quot;find&quot;</i><i></i></p>

<pre>  my $change = $changelist-&gt;find($id);
  my $change = $changelist-&gt;find($change_name);
  my $change = $changelist-&gt;find($tag_name);
  my $change = $changelist-&gt;find(&quot;$change_name\@$tag_name&quot;);
</pre>
<p>Tries to find and return a change based on the argument. If no tag is specified, finds and returns the first instance of the named change. Otherwise, it returns the change as of the specified tag. Unlike get(), it will not throw an error if more than one change exists with the specified name, but will return the first instance.</p>
<p><i>&quot;append&quot;</i><i></i></p>

<pre>  $changelist-&gt;append(@changes);
</pre>
<p>Append one or more changes to the list. Does not check for duplicates, so use with care.</p>
<p><i>&quot;index_tag&quot;</i><i></i></p>

<pre>  $changelist-&gt;index_tag($index, $tag);
</pre>
<p>Index the tag at the specified index. That is, the tag is assumed to be associated with the change at the specified index, and so the internal look up table is updated so that the change at that index can be found via the tag's name and ID.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Plan</dt> 
<dd>The Sqitch plan.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
