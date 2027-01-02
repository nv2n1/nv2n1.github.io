---
title: "App::Sqitch::Role::RevertDeployCommand(3)"
name: "app-sqitch-role-revertdeploycommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-role-revertdeploycommand/"
description: "App::Sqitch::Role::RevertDeployCommand – A command that reverts and deploys"
---

<p>App::Sqitch::Role::RevertDeployCommand - A command that reverts and deploys</p> <h2>Synopsis</h2>
<pre><code>  package App::Sqitch::Command::rebase;
  extends 'App::Sqitch::Command';
  with 'App::Sqitch::Role::RevertDeployCommand';</code></pre><h2>Description</h2>
<p>This role encapsulates the common attributes and methods required by commands that both revert and deploy.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::checkout-&gt;options;
</pre>
<p>Adds options common to the commands that revert and deploy.</p>
<p><i>&quot;configure&quot;</i><i></i></p>
<p>Configures the options common to commands that revert and deploy.</p> <h3>Attributes</h3>
<p><i>&quot;log_only&quot;</i><i></i></p>
<p>Boolean indicating whether to log the deploy without running the scripts.</p>
<p><i>&quot;lock_timeout&quot;</i><i></i></p>
<p>The number of seconds to wait for an exclusive advisory lock on the target, for engines that support the feature.</p>
<p><i>&quot;no_prompt&quot;</i><i></i></p>
<p>Boolean indicating whether or not to prompt the user to really go through with the revert.</p>
<p><i>&quot;prompt_accept&quot;</i><i></i></p>
<p>Boolean value to indicate whether or not the default value for the prompt, should the user hit &quot;return&quot;, is to accept the prompt or deny it.</p>
<p><i>&quot;strict&quot;</i><i></i></p>
<p>Boolean value to indicate whether or not strict mode is enabled; if so, use of these commands is prohibited.</p>
<p><i>&quot;target&quot;</i><i></i></p>
<p>The deployment target URI.</p>
<p><i>&quot;verify&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run verify scripts after deploying changes.</p>
<p><i>&quot;mode&quot;</i><i></i></p>
<p>Deploy mode, one of &quot;change&quot;, &quot;tag&quot;, or &quot;all&quot;.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Command::rebase</dt> 
<dd>The &quot;rebase&quot; command reverts and deploys changes.</dd> 
<dt>App::Sqitch::Command::checkout</dt> 
<dd>The &quot;checkout&quot; command takes a VCS commit name, determines the last change in common with the current commit, reverts to that change, then checks out the named commit and re-deploys.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
