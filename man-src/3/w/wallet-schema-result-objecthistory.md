---
title: "Wallet::Schema::Result::ObjectHistory(3)"
name: "wallet-schema-result-objecthistory"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-schema-result-objecthistory/"
description: "Wallet::Schema::Result::ObjectHistory – Wallet schema for object history"
---

<p>Wallet::Schema::Result::ObjectHistory – Wallet schema for object history</p>  <h2>ACCESSORS</h2> <h3>oh_id</h3>
<pre>  data_type: 'integer'
  is_auto_increment: 1
  is_nullable: 0
</pre> <h3>oh_type</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 16
</pre> <h3>oh_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>oh_action</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 16
</pre> <h3>oh_field</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 16
</pre> <h3>oh_type_field</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>oh_old</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>oh_new</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 255
</pre> <h3>oh_by</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>oh_from</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 255
</pre> <h3>oh_on</h3>
<pre>  data_type: 'datetime'
  datetime_undef_if_invalid: 1
  is_nullable: 0
</pre>
