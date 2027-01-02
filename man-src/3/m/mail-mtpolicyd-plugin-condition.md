---
title: "Mail::MtPolicyd::Plugin::Condition(3)"
name: "mail-mtpolicyd-plugin-condition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-condition/"
description: "Mail::MtPolicyd::Plugin::Condition – mtpolicyd plugin for conditions based on session values"
---

<p>Mail::MtPolicyd::Plugin::Condition – mtpolicyd plugin for conditions based on session values</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Will return an action, score or execute further plugins if the specified condition matched.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>key (required)</dt> 
<dd>The name of the variable to check. <p>Syntax is</p>  <pre>  (&lt;scope&gt;:)?&lt;variable-name&gt;
    </pre> <p>If no scope is give it defaults to request.</p> <p>Possible scopes are:</p> </dd>
</dl> <dl> 
<dt>session, s</dt> 
<dd>Session variables.</dd> 
<dt>request, r</dt> 
<dd>Request attribute variables.</dd>
</dl> <p>Examples:</p>

<pre>  session:user_policy
  s:user_policy
  request:queue_id
  r:queue_id
  queue_id
</pre> <p>At least one of the following parameters should be given or your condition will never match:</p>
<dl> 
<dt>match (default: empty)</dt> 
<dd>Simple string equal match.</dd> 
<dt>re_match (default: empty)</dt> 
<dd>Match content of the session variable against an regex.</dd> 
<dt>lt_match (default: empty)</dt> 
<dd>Match if numerical less than.</dd> 
<dt>gt_match (default: empty)</dt> 
<dd>Match if numerical greater than.</dd> 
<dt>invert (default: 0)</dt> 
<dd>If set to 1 the logic will be inverted.</dd>
</dl>
<p>Finally an action must be specified.</p>
<p>First the score will be applied then the action will be executed or if specified additional plugins will be executed.</p>
<dl> 
<dt>action (default: empty)</dt> 
<dd>The action to return when the condition matched.</dd> 
<dt>score (default: empty)</dt> 
<dd>The score to add if the condition matched.</dd> 
<dt>Plugin (default: empty)</dt> 
<dd>Execute this plugins when the condition matched.</dd>
</dl> <h2>EXAMPLE: use of postfix policy_context</h2>
<p>The policy_context of postfix could be used to trigger checks in mtpolicyd.</p>
<p>To activate additional checks in mtpolicyd from within postfix use may use a configuration in postfix main.cf like:</p>

<pre>  # check, no additional checks
  check_policy_service inet:localhost:12345
  ...
  # check with additional checks!
  check_policy_service { inet:localhost:12345, policy_context=strict_checks }
</pre>
<p>In mtpolicyd.conf:</p>

<pre>  &lt;Plugin if-strict-checks&gt;
    module = &quot;Condition&quot;
    key = &quot;policy_context&quot;
    match = &quot;strict_checks&quot;
    &lt;Plugin strict-check&gt;
      # ...
    &lt;/Plugin&gt;
    # more checks ...
  &lt;/Plugin&gt;
</pre>
<p>The policy_context feature will be available in postfix 3.1 and later.</p>
<p>If you need completely different checks consider using the vhost_by_policy_context (mtpolicyd) option with different virtual hosts.</p> <h2>EXAMPLE: execute postgrey action in postfix</h2>
<p>If the session variable &quot;greylisting&quot; is &quot;on&quot; return the postfix action &quot;postgrey&quot;:</p>

<pre>  &lt;Plugin trigger-greylisting&gt;
    module = &quot;Condition&quot;
    key = &quot;greylisting&quot;
    match = &quot;on&quot;
    action = &quot;postgrey&quot;
  &lt;/Plugin&gt;
</pre>
<p>The variable may be set by a UserConfig module like SqlUserConfig.</p>
<p>The postgrey action in postfix may look like:</p>

<pre>  smtpd_restriction_classes = postgrey
  postgrey = check_policy_service inet:127.0.0.1:11023
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
