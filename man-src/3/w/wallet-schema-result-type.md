---
title: "Wallet::Schema::Result::Type(3)"
name: "wallet-schema-result-type"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-schema-result-type/"
description: "Wallet::Schema::Result::Type – Wallet schema for object types"
---

<p>Wallet::Schema::Result::Type – Wallet schema for object types</p> <h2>DESCRIPTION</h2>
<p>This is a normalization table used to constrain the values in other tables. It contains the types of wallet objects that are considered valid, and the modules that govern each.</p>
<p>By default it contains the following entries:</p>

<pre>  insert into types (ty_name, ty_class)
      values ('file', 'Wallet::Object::File');
  insert into types (ty_name, ty_class)
      values ('keytab', 'Wallet::Object::Keytab');
</pre>
<p>If you have extended the wallet to support additional object types , you will want to add additional rows to this table mapping those types to Perl classes that implement the object APIs.</p> <h2>ACCESSORS</h2> <h3>ty_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 16
</pre> <h3>ty_class</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 64
</pre>
