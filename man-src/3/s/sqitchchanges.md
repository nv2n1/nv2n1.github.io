---
title: "sqitchchanges(3)"
name: "sqitchchanges"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitchchanges/"
description: "sqitchchanges – Specifying changes for Sqitch"
---

<p>sqitchchanges - Specifying changes for Sqitch</p> <h2>Description</h2>
<p>Many Sqitch commands take change parameters as arguments. Depending on the command, they denote a specific change or, for commands which walk change history or the change plan (such as &quot;sqitch log&quot;), all changes which can be reached from that change. Most commands search the plan for the relevant change, though some, such as &quot;sqitch revert&quot; and &quot;sqitch log&quot;, search the database for the change.</p> <h3>Change Names</h3>
<p>A change name, such as that passed to &quot;sqitch add&quot; and written to the plan file, has a few limitations on the characters it may contain. The rules are:</p>
<ul> <li>Must be at least one character.</li> <li>Must contain no blank characters.</li> <li>The first character may not be punctuation.</li> <li>Last letter may not be punctuation.</li> <li>Must not end in &quot;~&quot;, &quot;^&quot;, &quot;/&quot;, &quot;=&quot;, or &quot;%&quot; followed by digits.</li> <li>All other characters may be any UTF-8 character other than &quot;:&quot;, &quot;@&quot;, &quot;#&quot;, and &quot;\&quot;.</li>
</ul>
<p>Note that &quot;_&quot; (underscore) is never considered punctuation. Some examples of valid names:</p>
<dl> 
<dt>&quot;foo&quot;</dt> 
 
<dt>12</dt> 
 
<dt>&quot;t&quot;</dt> 
 
<dt>6</dt> 
 
<dt>&quot;阱阪阬&quot;</dt> 
 
<dt>&quot;阱阪阬92&quot;</dt> 
 
<dt>&quot;foo/bar&quot;</dt> 
 
<dt>&quot;beta1&quot;</dt> 
 
<dt>&quot;foo_&quot;</dt> 
 
<dt>&quot;_foo&quot;</dt> 
 
<dt>&quot;v1.0-1b&quot;</dt> 
 
<dt>&quot;v1.2-1&quot;</dt> 
 
<dt>&quot;v1.2+1&quot;</dt> 
 
<dt>&quot;v1.2_1&quot;</dt> 

</dl>
<p>Some examples of invalid names:</p>
<dl> 
<dt>&quot;^foo&quot;</dt> 
 
<dt>&quot;foo^&quot;</dt> 
 
<dt>&quot;foo^6&quot;</dt> 
 
<dt>&quot;foo^666&quot;</dt> 
 
<dt>%hi</dt> 
 
<dt>&quot;hi!&quot;</dt> 
 
<dt>&quot;foo@bar&quot;</dt> 
 
<dt>&quot;foo:bar&quot;</dt> 
 
<dt>&quot;foo\bar&quot;</dt> 
 
<dt>&quot;+foo&quot;</dt> 
 
<dt>&quot;-foo&quot;</dt> 
 
<dt>@foo</dt> 

</dl> <h3>Tag Names</h3>
<p>A tag name, such as that passed to &quot;sqitch tag&quot; and written to the plan file, adhere by the same rules as &quot;Change Names&quot; with one additional limitation: tags must not contain a slash character (&quot;/&quot;). Example valid change name but invalid tag name:</p>
<dl> 
<dt>&quot;foo/bar&quot;</dt> 

</dl> <h2>Specifying Changes</h2>
<p>A change parameter names a change object. It uses what is called an extended SHA1 syntax. Here are various ways to spell change names:</p>
<dl> 
<dt>&quot;&lt;change_name&gt;&quot;, e.g., &quot;users_table&quot;</dt> 
<dd>The name of a change itself, as it was added to the plan via &quot;sqitch add&quot;.</dd> 
<dt>&quot;@&lt;tag_name&gt;&quot;, e.g., @rc1</dt> 
<dd>The change as of the named tag. Tags can be added to the plan via &quot;sqitch tag&quot;.</dd> 
<dt>&quot;&lt;change_name&gt;@&lt;tag_name&gt;&quot;, e.g., &quot;users_table@beta1&quot;</dt> 
<dd>The named change as of a tag, also known as a tag-qualified change name. For change iteration commands (such as &quot;sqitch log&quot;), this means the instance of a change with that name before the specified tag. For dependency parameters (such as in &quot;sqitch add&quot;), this means any instance of a change just before that tag, or at any time after the tag.</dd> 
<dt>&quot;&lt;sha1&gt;&quot;, e.g., &quot;40763784148fa190d75bad036730ef44d1c2eac6&quot;</dt> 
<dd>The change full SHA1 ID (40-byte hexadecimal string). In some cases, such as &quot;sqitch add&quot;, the ID may refer to a change in another Sqitch project.</dd> 
<dt>&quot;&lt;project&gt;:&lt;change_name&gt;&quot;, e.g., &quot;mybase:users_table&quot;</dt> 
<dd>The name of a change in a specific project. Non-SHA1 change parameters without a project prefix are assumed to belong to the current project. Most useful for declaring a dependency on a change from another project in &quot;sqitch add&quot;.</dd> 
<dt>&quot;&lt;project&gt;:@&lt;tag_name&gt;&quot;, e.g., &quot;mybase:@rc1&quot;</dt> 
<dd>The name of a tag in an the named project.</dd> 
<dt>&quot;&lt;project&gt;:&lt;change_name&gt;@&lt;tag_name&gt;&quot;, e.g., &quot;project:users_table@beta1&quot;</dt> 
<dd>A tag-qualified named change in the named project.</dd> 
<dt>&quot;&lt;project&gt;:&lt;sha1&gt;&quot;, e.g., &quot;mybase:40763784148fa190d75bad036730ef44d1c2eac6&quot;</dt> 
<dd>The full SHA1 ID from another project. Probably redundant, since the SHA1 I should itself be sufficient. But useful for declaring dependencies in the current project so that &quot;sqitch add&quot; or &quot;sqitch rework&quot; will validate that the specified change is in the current project.</dd> 
<dt>@HEAD</dt> 
 
<dt>&quot;HEAD&quot;</dt> 
<dd>Special symbolic name for the last change in the plan.</dd> 
<dt>@ROOT</dt> 
 
<dt>&quot;ROOT&quot;</dt> 
<dd>Special symbolic name for the first change in the plan.</dd> 
<dt>&quot;&lt;change&gt;^&quot;, e.g., &quot;@HEAD^^&quot;, &quot;@HEAD^3&quot;, &quot;@beta^2&quot;</dt> 
<dd>A suffix &quot;^&quot; to a symbolic or actual name means the change <i>prior</i> to that change. Two &quot;^&quot;s indicate the second prior change. Additional prior changes can be specified as &quot;^&lt;n&gt;&quot;, where &quot;&lt;n&gt;&quot; represents the number of changes to go back.</dd> 
<dt>&quot;&lt;change&gt;~&quot;, e.g., &quot;@ROOT~&quot;, &quot;@ROOT~~&quot;, &quot;@bar~4&quot;</dt> 
<dd>A suffix &quot;~&quot; to a symbolic or actual name means the change <i>after</i> that change. Two &quot;~&quot;s indicate the second following change. Additional following changes can be specified as &quot;~&lt;n&gt;&quot;, where &quot;&lt;n&gt;&quot; represents the number of changes to go forward.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
