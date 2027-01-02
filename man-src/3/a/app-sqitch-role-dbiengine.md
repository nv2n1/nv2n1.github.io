---
title: "App::Sqitch::Role::DBIEngine(3)"
name: "app-sqitch-role-dbiengine"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-role-dbiengine/"
description: "App::Sqitch::Command::checkout – An engine based on the DBI"
---

<p>App::Sqitch::Command::checkout - An engine based on the DBI</p> <h2>Synopsis</h2>
<pre><code>  package App::Sqitch::Engine::sqlite;
  extends 'App::Sqitch::Engine';
  with 'App::Sqitch::Role::DBIEngine';</code></pre><h2>Description</h2>
<p>This role encapsulates the common attributes and methods required by DBI-powered engines.</p> <h2>Interface</h2> <h3>Instance Methods</h3>
<p><i>&quot;earliest_change_id&quot;</i><i></i></p>
<p><i>&quot;latest_change_id&quot;</i><i></i></p>
<p><i>&quot;current_state&quot;</i><i></i></p>
<p><i>&quot;current_changes&quot;</i><i></i></p>
<p><i>&quot;current_tags&quot;</i><i></i></p>
<p><i>&quot;search_events&quot;</i><i></i></p>
<p><i>&quot;registered_projects&quot;</i><i></i></p>
<p><i>&quot;register_project&quot;</i><i></i></p>
<p><i>&quot;is_deployed_change&quot;</i><i></i></p>
<p><i>&quot;are_deployed_changes&quot;</i><i></i></p>
<p><i>&quot;log_deploy_change&quot;</i><i></i></p>
<p><i>&quot;log_fail_change&quot;</i><i></i></p>
<p><i>&quot;changes_requiring_change&quot;</i><i></i></p>
<p><i>&quot;name_for_change_id&quot;</i><i></i></p>
<p><i>&quot;log_new_tags&quot;</i><i></i></p>
<p><i>&quot;log_revert_change&quot;</i><i></i></p>
<p><i>&quot;begin_work&quot;</i><i></i></p>
<p><i>&quot;finish_work&quot;</i><i></i></p>
<p><i>&quot;rollback_work&quot;</i><i></i></p>
<p><i>&quot;is_deployed_tag&quot;</i><i></i></p>
<p><i>&quot;deployed_changes&quot;</i><i></i></p>
<p><i>&quot;deployed_changes_since&quot;</i><i></i></p>
<p><i>&quot;load_change&quot;</i><i></i></p>
<p><i>&quot;change_offset_from_id&quot;</i><i></i></p>
<p><i>&quot;change_id_offset_from_id&quot;</i><i></i></p>
<p><i>&quot;change_id_for&quot;</i><i></i></p>
<p><i>&quot;registry_version&quot;</i><i></i></p>
<p><i>&quot;error_handler&quot;</i><i></i></p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Engine::pg</dt> 
<dd>The PostgreSQL engine.</dd> 
<dt>App::Sqitch::Engine::sqlite</dt> 
<dd>The SQLite engine.</dd> 
<dt>App::Sqitch::Engine::oracle</dt> 
<dd>The Oracle engine.</dd> 
<dt>App::Sqitch::Engine::mysql</dt> 
<dd>The MySQL engine.</dd> 
<dt>App::Sqitch::Engine::vertica</dt> 
<dd>The Vertica engine.</dd> 
<dt>App::Sqitch::Engine::exasol</dt> 
<dd>The Exasol engine.</dd> 
<dt>App::Sqitch::Engine::snowflake</dt> 
<dd>The Snowflake engine.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
