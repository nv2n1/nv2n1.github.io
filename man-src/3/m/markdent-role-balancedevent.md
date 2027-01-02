---
title: "Markdent::Role::BalancedEvent(3)"
name: "markdent-role-balancedevent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-balancedevent/"
description: "Markdent::Role::BalancedEvent – A parameterized role for events which can check if they balance another event"
---

<p>Markdent::Role::BalancedEvent – A parameterized role for events which can check if they balance another event</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role provides behavior for start and end events which can be checked for a balancing event. This includes things like strong, emphasis, and code start/end events.</p> <h2>ROLE PARAMETERS</h2>
<p>This role accepts the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>compare =&gt; [ ... ] <p>This should be a list of attribute names which will be compared between the start and end events.</p> </dd>
</dl> <h2>METHODS</h2>
<p>This role provides the following methods:</p> <h3>$event-&gt;balances_event($event2)</h3>
<p>Given an event, this returns true if two events balance each other. This is done by comparing types (StartCode matches EndCode), as well as the attributes provided in the compare parameter.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
