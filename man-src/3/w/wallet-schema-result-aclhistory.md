---
title: "Wallet::Schema::Result::AclHistory(3)"
name: "wallet-schema-result-aclhistory"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-schema-result-aclhistory/"
description: "Wallet::Schema::Result::AclHistory – Wallet schema for ACL history"
---

<p>Wallet::Schema::Result::AclHistory – Wallet schema for ACL history</p>  <h2>ACCESSORS</h2> <h3>ah_id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>ah_acl</h3>
<pre>  data_type: 'integer'
  is_nullable: 0
</pre> <h3>ah_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ah_action</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 16
</pre> <h3>ah_scheme</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 32
</pre> <h3>ah_identifier</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>ah_by</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>ah_from</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>ah_on</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 0
</pre>
