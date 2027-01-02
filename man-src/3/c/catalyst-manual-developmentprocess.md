---
title: "Catalyst::Manual::DevelopmentProcess(3)"
name: "catalyst-manual-developmentprocess"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-developmentprocess/"
description: "Catalyst::Manual::DevelopmentProcess – Administrative structure of the Catalyst Development Process"
---

<p>Catalyst::Manual::DevelopmentProcess – Administrative structure of the Catalyst Development Process</p> <h2>Contributing to Catalyst</h2>
<p>The main philosophy behind Catalyst development can be summarized as:</p>

<pre>    Patches welcome!
</pre>
<p>Everyone is welcome (and will be encouraged) to contribute to Catalyst in whatever capacity they're able to. People in #catalyst-dev will be more than happy to talk newcomers through contributing their first patch, or how best to go about their first CPAN extension module....</p> <h2>Catalyst development</h2> <h3>Discussing proposed bugfixes or improvements</h3>
<p>&lt;http://wiki.catalystframework.org/wiki/#Community&gt; has information about how to get in touch with the Catalyst &quot;community&quot;. In particular, you would want to discuss a proposed change on the mailing list:</p>

<pre>    http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst-dev
</pre>
<p>or on IRC:</p>

<pre>    irc://irc.perl.org/catalyst-dev
    http://wiki.catalystframework.org/wiki/livegroups
</pre>
<p>Usually, the core team will be more than happy for you to contribute, and will talk you through how to submit a patch, or get a &quot;commit bit&quot;.</p> <h3>Repositories</h3>
<p>The Catalyst git repository can be found at:</p>

<pre>    read: git://git.shadowcat.co.uk/catagits/PROJECTNAME
    write: catagits@git.shadowcat.co.uk:PROJECTNAME
    browser: https://git.shadowcat.co.uk/gitweb/gitweb.cgi
</pre> <h3>Schedule</h3>
<p>There is no dated release cycle for Catalyst. New releases will be made when sufficient small fixes have accumulated; or an important bugfix, or significant feature addition, is completed.</p> <h2>The Catalyst Core Team</h2>
<p>The intention of the Catalyst Core Team is to maintain and support the Catalyst framework, in order for it to be a viable and stable framework for developing web-based MVC applications. This includes both technical decisions about the Catalyst core distribution, and public relations relating to the Catalyst framework as a whole.</p>
<p>The current goals of the Catalyst core development team are stability, performance, and a properly paced addition of features, with a focus on extensibility.</p>
<p>The core team is concerned with the 'core' Catalyst distributions (i.e. Catalyst::Runtime, Catalyst::Devel and Catalyst::Manual), and also tries to encourage best practices for extension authors, and cooperation and shared vision within the Catalyst community.</p> <h3>Membership</h3>
<p>The Catalyst Core Team consists of the developers who have full commit privileges to the entire Catalyst source tree, and who have made a significant contribution to the core Catalyst distributions, and various extensions and plugins.</p>
<p>In addition, the core team includes members that have non-technical roles, such as marketing, legal, or economic responsibilities.</p>
<p>Currently, the Core Team consists of the following people:</p>
<dl> 
<dt>Brian Cassidy</dt> 
 
<dt>Andy Grundman</dt> 
 
<dt>Christian Hansen</dt> 
 
<dt>Yuval Kogman</dt> 
 
<dt>Marcus Ramberg</dt> 
 
<dt>Jonathan Rockway</dt> 
 
<dt>Jesse Sheidlower</dt> 
 
<dt>Matt S. Trout</dt> 
 
<dt>Florian Ragwitz</dt> 
 
<dt>Tomas Doran</dt> 

</dl>
<p>New members of the Core Team must be accepted by a 2/3 majority by the current members.</p> <h3>Technical Decisions.</h3>
<p>Any change to the Catalyst core which can not be conceived as a correction of an error in the current feature set will need to be accepted by at least 3 members of the Core Team before it can be committed to master (which is the basis for CPAN releases). Anyone with access is at any time free to make a branch to develop a proof of concept for a feature to be committed to master.</p> <h3>Organizational and Philosophical Decisions.</h3>
<p>Any organizational or philosophical decision should be decided by majority vote. Thus it should be a goal of the organization that its membership number should at any time be an odd number, to render it effective with regards to decision making. The exceptions to this rule are changes to this charter and additions to the membership of the Core Team, which require a 2/3 majority.</p> <h3>CPAN Releases</h3>
<p>Planned releases to CPAN should be performed by the release manager, at the time of writing Marcus Ramberg, or the deputy release manager, at the time of writing Florian Ragwitz. In the case of critical error correction, any member of the Core Team can perform a rescue release.</p> <h3>Public statements from the Core Team</h3>
<p>The Core Team should strive to appear publicly as a group when answering questions or other correspondence. In cases where this is not possible, the same order as for CPAN releases applies.</p> <h3>New Catalyst Extensions</h3>
<p>As Catalyst is deliberately designed for extension, there is an ecosystem of several hundred Catalyst extensions that can be found on CPAN.</p>
<p>See Catalyst::Manual::ExtendingCatalyst for more information on how to extend Catalyst in various ways and how to write CPANable components for Catalyst which can be reused in many applications.</p>
<p>It is recommended to post a request for comments to the Catalyst mailing list, or ask around in the #catalyst IRC channel before starting to implement something, as another member of the community is likely to have example or prototype code that you can reuse, and members of the community and core team are happy to advise on the best way to implement a generic solution to a particular problem.</p>
<p>This could save you duplicate work, and will help you produce a better thought out and designed extension.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
