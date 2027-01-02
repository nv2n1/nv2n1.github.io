---
title: "Config::Model::models::Dpkg::Patch(3)"
name: "config-model-models-dpkg-patch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-patch/"
description: "Config::Model::models::Dpkg::Patch – Configuration class Dpkg::Patch"
---

<p>Config::Model::models::Dpkg::Patch – Configuration class Dpkg::Patch</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>Synopsis - short description of the patch</h3>
<p>This line is stored in the first line of DEP-3 description field. <i> Optional. Type uniline. </i></p> <h3>Description</h3>
<p>verbose explanation of the patch and its history. <i> Optional. Type string. </i></p> <h3>Subject</h3>
<p><i> Optional. Type uniline. </i></p> <h3>Bug - URL for related upstream bug(s)</h3>
<p>This field contains one URL pointing to the related bug (possibly fixed by the patch). The Bug field is reserved for the bug URL in the upstream bug tracker. Those fields can be used multiple times if several bugs are concerned.</p>
<p>The vendor name is explicitly encoded in the field name so that vendors can share patches among them without having to update the meta-information in most cases. The upstream bug URL is special cased because it's the central point of cooperation and it must be easily distinguishable among all the bug URLs.</p>
<p>To get a vendor bug (like Bug-Foo) in the graphical editor, right-click on the patch name, enter &quot;&quot;Bug-Foo&quot;&quot; (or any other value) in the &quot;&quot;accept:&quot;&quot; entry and hit &quot;Return&quot;. A new element will be created that you can fill like the &quot;Bug&quot; field. <i> Optional. Type list of uniline. </i></p> <h3>Bug-Debian - URL for related bug in Debian BTS</h3>
<p>This field contains one URL pointing to the related bug (possibly fixed by the patch). The Bug-Debian field is reserved for the bug URL in Debian BTS. Those fields can be used multiple times if several bugs are concerned. <i> Optional. Type list of uniline. </i></p> <h3>Forwarded</h3>
<p>Any value other than &quot;no&quot; or &quot;not-needed&quot; means that the patch has been forwarded upstream. Ideally the value is an URL proving that it has been forwarded and where one can find more information about its inclusion status.</p>
<p>If the field is missing, its implicit value is &quot;yes&quot; if the &quot;Bug&quot; field is present, otherwise it's &quot;no&quot;. The field is really required only if the patch is vendor specific, in that case its value should be &quot;not-needed&quot; to indicate that the patch must not be forwarded upstream (whereas &quot;no&quot; simply means that it has not yet been done).</p>
<p><i> Optional. Type uniline. </i></p> <h3>Author</h3>
<p>This field can be used to record the name and email of the patch author (ex: &quot;John Bear &lt;foo@example.com&gt;&quot;). Its usage is recommended when the patch author did not add copyright notices for his work in the patch itself. It's also a good idea to add this contact information when the patch needs to be maintained over time because it has very little chance of being integrated upstream. This field can be used multiple times if several people authored the patch. <i> Optional. Type list of uniline. </i></p> <h3>Origin</h3>
<p>This field should document the origin of the patch. In most cases, it should be a simple URL. For patches backported/taken from upstream, it should point into the upstream VCS web interface when possible, otherwise it can simply list the relevant commit identifier (it should be prefixed with &quot;commit:&quot; in that case). For other cases, one should simply indicate the URL where the patch was taken from (mailing list archives, distribution bugtrackers, etc.) when possible.</p>
<p>The field can be optionally prefixed with a single keyword followed by a comma and a space to categorize the origin. The allowed keywords are &quot;upstream&quot; (in the case of a patch cherry-picked from the upstream VCS), &quot;backport&quot; (in the case of an upstream patch that had to be modified to apply on the current version), &quot;vendor&quot; for a patch created by Debian or another distribution vendor, or &quot;other&quot; for all other kind of patches.</p>
<p>In general, a user-created patch grabbed in a BTS should be categorized as &quot;other&quot;. When copying a patch from another vendor, the meta-information (and hence this field) should be kept if present, or created if necessary with a &quot;vendor&quot; origin.</p>
<p>If the Author field is present, the Origin field can be omitted and it's assumed that the patch comes from its author. <i> Optional. Type string. </i></p> <h3>From</h3>
<p>Like Author field, this field can be used to record the name and email of the patch author (ex: &quot;John Bear &lt;foo@example.com&gt;&quot;). Its usage is recommended when the patch author did not add copyright notices for his work in the patch itself. It's also a good idea to add this contact information when the patch needs to be maintained over time because it has very little chance of being integrated upstream. This field can be used multiple times if several people authored the patch. <i> Optional. Type list of uniline. </i></p> <h3>Reviewed-by</h3>
<p>This field can be used to document the fact that the patch has been reviewed and approved by someone. It should list her name and email in the standard format (similar to the example given for the Author field). This field can be used multiple times if several people reviewed the patch.</p>
<p><i> Optional. Type list of uniline. </i></p> <h3>Acked-by</h3>
<p>Synonym to Reviewd-by. This field can be used to document the fact that the patch has been reviewed and approved by someone. It should list her name and email in the standard format (similar to the example given for the Author field). This field can be used multiple times if several people reviewed the patch.</p>
<p><i> Optional. Type list of uniline. </i></p> <h3>Last-Update</h3>
<p>This field can be used to record the date when the meta-information was last updated. It should use the ISO date format YYYY-MM-DD. <i> Optional. Type uniline. </i></p> <h3>Applied-Upstream</h3>
<p>This field can be used to document the fact that the patch has been applied upstream. It may contain the upstream version expected to contain this patch, or the URL or commit identifier of the upstream commit (with commit identifiers prefixed with &quot;commit:&quot;, as in the Origin field), or both separated by a comma and a space. <i> Optional. Type uniline. </i></p> <h3>diff - actual patch</h3>
<p>This element contains the diff that will be used to patch the source. Do not modify unless you really know what you're doing. <i> Optional. Type string. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl>
