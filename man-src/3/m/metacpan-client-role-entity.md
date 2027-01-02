---
title: "MetaCPAN::Client::Role::Entity(3)"
name: "metacpan-client-role-entity"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-role-entity/"
description: "MetaCPAN::Client::Role::Entity – A role for MetaCPAN entities"
---

<p>MetaCPAN::Client::Role::Entity – A role for MetaCPAN entities</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>DESCRIPTION</h2>
<p>This is a role to be consumed by all MetaCPAN::Client entities. It provides common attributes and methods.</p> <h2>ATTRIBUTES</h2> <h3>data</h3>
<p>Hash reference containing all the entity data.</p>
<p>Entities are usually generated using &quot;new_from_request&quot; which sets the &quot;data&quot; attribute appropriately by picking the relevant information.</p>
<p>Required.</p> <h2>METHODS</h2> <h3>new_from_request</h3>
<p>Create a new entity object using a request hash. The hash represents the information returned from a MetaCPAN request. This also sets the data attribute.</p> <h3>BUILDARGS</h3>
<p>Perform type checks &amp; conversion for the incoming data.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
