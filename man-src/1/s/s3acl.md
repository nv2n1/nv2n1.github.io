---
title: "s3acl(1)"
name: "s3acl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3acl/"
description: "s3acl – Display or manipulate the ACL of AWS S3 buckets and items"
---

<p>s3acl – Display or manipulate the ACL of AWS S3 buckets and items</p> <h2>SYNOPSIS</h2>
<p>s3acl [options] [[bucket|bucket/key] ...]</p><pre><code> Options:
   --access-key    AWS Access Key ID
   --secret-key    AWS Secret Access Key
   --get           Output the ACL to STDOUT
     --xml           in raw XML form instead of parsed form
   --set           Modify the ACL
     --clear                remove all grants from the ACL
     --add grant,grant,...  add grants to the ACL
     --del grant,grant,...  remove matching grants from the ACL
     --xml                  apply the XML ACL from STDIN to the item
     --acl-short cannedacl  apply the "canned" ACL to the item
 Environment:
   AWS_ACCESS_KEY_ID
   AWS_ACCESS_KEY_SECRET</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Output what is being done as it is done.</dd> 
<dt><b>--access-key</b> and <b>--secret-key</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>--access-key</b> is the &quot;Access Key ID&quot;, and <b>--secret-key</b> is the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS account, and should be kept confidential. <p>The access keys MUST be specified, either via these command line parameters, or via the <b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b> environment variables.</p> <p>Specifying them on the command line overrides the environment variables.</p> </dd> 
<dt><b>--secure</b></dt> 
<dd>Uses SSL/TLS HTTPS to communicate with the AWS service, instead of HTTP.</dd> 
<dt><b>--get</b></dt> 
<dd>Retrieve and display the ACL for each specified bucket or item.</dd> 
<dt><b>--xml</b></dt> 
<dd>When used with the <b>--get</b> option, outputs to stdout the raw XML, instead of parsed format. This raw XML is documented in the &quot;Amazon S3 Developer Guide&quot;. <p>If more than one bucket or item is specified, the XML ACL for each will be output, concatenated together. This is probably not very useful.</p> <p>The raw XML output can be used as input for the <b>--set</b> option, like so:</p>  <pre>  s3acl --get --xml bucketA | s3acl --set --xml bucketB bucketC
    </pre> <p>This does not work when specifying more than one bucket or item to the <b>--get</b> option, because the concatenation of multiple XML ACLs is not a valid XML ACL.</p> </dd> 
<dt><b>--set</b></dt> 
<dd>Instead of displaying the ACL, modify it. An ACL can be modified by using <b>--clear</b>, <b>--add</b>, and <b>--del</b>, or by using <b>--xml</b>, or by using <b>--acl-short</b>.</dd> 
<dt><b>--clear</b></dt> 
<dd>Removes all of the grants from the ACL. This includes access by the owner of the bucket or item. This is done before the <b>--add</b> or <b>--del</b> options are applied, no matter what order options are specified on the command line. <p>It is usually accompanied by the <b>--add</b> option to add some grants back to the now empty ACL.</p> </dd> 
<dt><b>--del</b></dt> 
<dd>Remove matching grants from the ACL. This is done before the <b>--add</b> option is applied, no matter what order options are specified on the command line. <p>Grants are specified in parsed form, and then joined together by commas with no whitespace.</p> <p>There is an extension to the parsed grant format. If the grantee is specified as &quot;ANY&quot;, then it matches any and all grantees in the ACL. If the permission is specified as &quot;ANY&quot;, then it matches any permission. Thus</p>  <pre>  s3acl --set --del ANY:READ mybucket
    </pre> <p>removes all grants that give READ permission, and</p>  <pre>  s3acl --set --del someuserid:ANY mybucket
    </pre> <p>removes all grants to the user someuserid</p>  <pre>  s3acl --set --del ANY:ANY mybucket
    </pre> <p>does the same thing as</p>  <pre>  s3acl --set --clear mybucket
    </pre> <p>Due to a limitation in the semantics of the S3 API, it is not possible to delete a grantee by email address, only by canonical ID.</p> </dd> 
<dt><b>--add</b></dt> 
<dd>Add the specified grants to the ACL. Grants are specified in parsed form, and then joined together by commas with no whitespace. <p>It is possible to add the same grant to a bucket or item more than once. This is a surprising behavior of the S3 service.</p> </dd> 
<dt><b>--xml</b></dt> 
<dd>When used with <b>--set</b>, and instead of using &lt;--clear&gt;, &lt;--del&gt;, and <b>--add</b>, read a raw XML ACL from STDIN, and then apply it to each given bucket or item. This will completely overwrite the existing ACL for each given bucket or item.</dd> 
<dt><b>--acl-short</b></dt> 
<dd>Instead of using &lt;--clear&gt;, &lt;--del&gt;, and <b>--add</b>, or using &lt;--xml&gt;, apply a &quot;canned ACL&quot; to each given bucket or item. This will completely overwrite the existing ACL for each given bucket or item. <p>The following canned ACLs are currently defined by S3:</p> </dd>
</dl> <dl> 
<dt><b>private</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. No one else has any access rights. This is the default for newly created buckets and items.</dd> 
<dt><b>public-read</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. The anonymous principal is granted &quot;READ&quot; access.</dd> 
<dt><b>public-read-write</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. <p>The anonymous principal is granted &quot;READ&quot; and &quot;WRITE&quot; access. This is a useful policy to apply to a bucket, if you intend for any anonymous user to PUT objects into the bucket.</p> </dd> 
<dt><b>authenticated-read</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot; . Any principal authenticated as a registered Amazon S3 user is granted &quot;READ&quot; access.</dd>
</dl> 
<dl> 
<dt><b>bucket</b> or <b>bucket/key</b></dt> 
<dd>One or more bucket names or bucket and key names, specifies an item. As many as possible will be be processed. <p>If just a bucket name is given, the ACL for that bucket is retrieved or modified.</p> <p>If a bucket name and a key, separated by a slash, is given, the ACL for that key in that bucket is retrieved or modified.</p> <p>If a bucket name begins with one or more dashes, it might be mistaken for a command line option. If this is the case, separate the command line options from the bucket or bucket/key names with two dashes, like so:</p>  <pre>  s3acl --get -- --bucketname/keyname
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>AWS_ACCESS_KEY_ID</b> contains the &quot;Access Key ID&quot;, and <b>AWS_ACCESS_KEY_SECRET</b> contains the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS service, and should be kept confidential. <p>The access keys MUST be specified, either via these environment variables, or via the <b>--access-key</b> and <b>--secret-key</b> command line parameters.</p> <p>If the command line parameters are set, they override these environment variables.</p> </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration options will be read from the file &quot;~/.s3-tools&quot; if it exists. The format is the same as the command line options with one option per line. For example, the file could contain:</p>

<pre>    --access-key &lt;AWS access key&gt;
    --secret-key &lt;AWS secret key&gt;
    --secure
</pre>
<p>This example configuration file would specify the AWS access keys and that a secure connection using HTTPS should be used for all communications.</p> <h2>DESCRIPTION</h2>
<p>Retrieves and outputs the Access Control List (ACL) of buckets and of items in buckets in the Amazon Simple Storage Service (S3).</p> <h3>Principals</h3>
<p>(Much of the following text is taken from the &quot;Amazon S3 Developer Guide (API Version 2006-03-01)&quot;.)</p>
<p>Every bucket and item has an Access Control List (ACL). When a request is made, S3 determines the principal making the request, and then checks the access control list to see if that principal is authorized to make the request. If the ACL contains an entry authorizing that principal to make this request, the request is allowed to proceed, otherwise an error is returned.</p>
<p>A principal may be someone with an AWS S3 account who has logged in, or &quot;authenticated&quot;. The principal might be the creator and owner of the bucket or item. Or the principal might be some anonymous web browser out on the internet.</p> <h3>ACL is sequence of grants. A grant is 1 grantee and 1 permission.</h3>
<p>An access control list is a sequence of grants. It may contain up to 100 grants. A grant is composed of one grantee, which is a description of the principal who will be allowed access, and one permission, which is a description of what that principal is allowed to do with that bucket or item.</p> <h3>User Grantee</h3>
<p>A user grantee must be registered as an Amazon.com customer, but does not have to be registered as an AWS customer.</p>
<p>When an ACL is read, the user grantee will be displayed in a canonical format, which consists of 64 hex characters. The exception is if the grantee is the owner. Amazon still stores and returns the grantee in canonical form, but this tool displays it as &quot;OWNER&quot;.</p> <h3>Group Grantee</h3>
<p>The only groups available are those pre-defined by S3. In the current release of S3, you cannot create your own group. There are currently two pre-defined groups.</p>
<p>The first is represented by the string &quot;WORLD&quot; by this tool. All principals, whether they are anonymous or authenticated, are considered part of this group.</p>
<p>The second is represented by the string &quot;USERS&quot; by this tool. Every non-anonymous principal is considered part of the group. Note that permission granted by virtue of this grant does not trump other access control considerations. For example, if a user is registered with AWS, they may be part of this group, but if they have not subscribed to S3, they will still not be granted access.</p>
<p>There is also a special pseudo group with the string &quot;ANY&quot;. It is used by the <b>--del</b> option to match against a ACL item to select for deletion.</p>
<p>If Amazon updates S3 to define any additional groups before this tool is updated, they will be represented as a URI surrounded by angle brackets.</p> <h3>Owner</h3>
<p>Every bucket and item in S3 has an owner attribute associated with it. The owner the user that created the bucket or item. The only way to change the owner of a bucket is to delete the bucket and create it again under a different user identity. The only way to change the owner of an item is to overwrite the item using a different identity.</p>
<p>The owner of a bucket or item is subject to the access control policy of that bucket or item just like everybody else, with two notable exceptions: The owner of a resource always has the ability to read and write the ACL of that resource, no matter what the associated ACL says. For example, as the owner of an item, you could remove yourself from the associated access control list, and find that you can no longer read the item's data and metadata. However, by virtue of being owner, you always have the right to re-grant yourself permissions to it. This policy prevents the situation where an item becomes &quot;stranded,&quot; with nobody able to ever modify or even delete it.</p> <h3>Permissions</h3>
<p>The permission in a grant describes the type of access to be granted to the respective grantee. The following permissions are supported:</p>
<dl> 
<dt>READ</dt> 
<dd>When applied to a bucket, this grants permission to list the bucket. When applied to an item, this grants permission to read the item data and/or metadata.</dd> 
<dt>WRITE</dt> 
<dd>When applied to a bucket, this grants permission to create, overwrite, and delete any item in the bucket. This permission is not supported for items (it is reserved for future use).</dd> 
<dt>READ_ACP</dt> 
<dd>Grants permission to read the access control policy (ACL and owner) for the applicable bucket or item. The owner of a bucket or item always has this permission implicitly.</dd> 
<dt>WRITE_ACP</dt> 
<dd>Grants permission to overwrite the ACP for the applicable bucket or item. The owner of a bucket or item always has this permission implicitly. Note that granting this permission is equivalent to granting FULL_CONTROL, because the grant recipient can now make any whatever changes to the ACP he or she likes!</dd> 
<dt>FULL_CONTROL</dt> 
<dd>This permission is short-hand for the union of READ, WRITE, READ_ACP, and WRITE_ACP permissions. It does not convey additional rights, and is provided only for convenience. It is probably unwise to give this permission to WORLD.</dd> 
<dt>ANY</dt> 
<dd>This is not really a permission, but is used by the <b>--del</b> option. It matches any permission to select a grant for deletion.</dd>
</dl> <h3>Default ACL</h3>
<p>If no ACL is provided at the time a bucket is created or an item written then a default ACL is created. The default ACL for new resources consists of a single grant that gives the owner of the resource (i.e. the principal making the request to create the bucket or to write the item) FULL_CONTROL permission. Note that if you overwrite an existing item, the ACL for the existing item is always overwritten as well, and defaulted back to OWNER:FULL_CONTROL if no explicit ACL is provided.</p> <h3>Raw XML ACL Format</h3>
<p>The XML ACL format is documented in the &quot;Amazon S3 Developer Guide&quot;.</p> <h3>Parsed ACL Format</h3>
<p>This tool parses the raw XML ACL format into a more readable form.</p>
<p>A parsed ACL consists of several lines. Comments are lines that begin with a hash character. Lines that are not comments are grants.</p>
<p>For buckets, the comments give the bucket name, and the Amazon canonical user string for the owner.</p>
<p>For items, the comments give the bucket name, the item key, and the Amazon canonical user string for the owner.</p>
<p>A grant is grantee string and a permission string, separated with a colon character. A grantee can be one of the strings &quot;OWNER&quot;, &quot;WORLD&quot;, or &quot;USERS&quot;, or a URI wrapped in angle brackets, or the email address of an Amazon user, or a Amazon canonical user string, which is 64 hex characters. A permission is one of the strings &quot;READ&quot;, &quot;WRITE&quot;, &quot;READ_ACP&quot;, &quot;WRITE_ACP&quot;, or &quot;FULL_CONTROL&quot;.</p>

<pre>  $ ./s3getacl example
  # bucket: example
  # owner: 5a1568e09392dad4b4ceb54f29f0a64d651a531350d6f720fbd2367eed995f08
  OWNER:FULL_CONTROL
  a00490decea9d0ad76e5ef8b450b3efa63861adccfb9197cfb42f837eb222df2:WRITE
  USERS:READ
  WORLD:READ
  $ ./s3getacl example/thingee
  # bucket: example
  # item: thingee
  # owner: 5a1568e09392dad4b4ceb54f29f0a64d651a531350d6f720fbd2367eed995f08
  OWNER:FULL_CONTROL
  $ _
</pre> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, this tool should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. This tool should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. This tool should support that.</p>
<p>Errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p>
<p>Trying to access a bucket or item that does not exist or is not accessible by the user generates less than helpful error messages.</p>
<p>Net::Amazon::S3 already uses XML::LibXML and XML::LibXML::XPathContext, so this tool should use those instead of using XML::Writer, to have fewer module dependences.</p>
<p>It is possible to add the same grant to a bucket or item more than once. This is a surprising behavior of the S3 service. Both identical grants will be removed by using the <b>--del</b> option.</p>
<p>Due to a limitation in the semantics of the S3 API, it is not possible to delete a grantee by email address, only by canonical ID.</p> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon:S3 Perl module.</p>
<p>The Amazon Simple Storage Service (S3) is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
