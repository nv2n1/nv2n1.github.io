---
title: "Wallet::Schema::Result::Object(3)"
name: "wallet-schema-result-object"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-schema-result-object/"
description: "Wallet::Schema::Result::Object – Wallet schema for an object"
---

<p>Wallet::Schema::Result::Object – Wallet schema for an object</p>  <h2>ACCESSORS</h2> <h3>ob_type</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 16
</pre> <h3>ob_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>ob_owner</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_acl_get</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_acl_store</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_acl_show</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_acl_destroy</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_acl_flags</h3>
<pre>  data_type: 'integer'
  is_nullable: 1
</pre> <h3>ob_expires</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 1
</pre> <h3>ob_created_by</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>ob_created_from</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>ob_created_on</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 0
</pre> <h3>ob_stored_by</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ob_stored_from</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ob_stored_on</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 1
</pre> <h3>ob_downloaded_by</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ob_downloaded_from</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ob_downloaded_on</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 1
</pre> <h3>ob_comment</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre>
