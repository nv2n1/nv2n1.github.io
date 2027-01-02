---
title: "Wallet::Schema::Result::AclScheme(3)"
name: "wallet-schema-result-aclscheme"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wallet-schema-result-aclscheme/"
description: "Wallet::Schema::Result::AclScheme – Wallet schema for ACL scheme"
---

<p>Wallet::Schema::Result::AclScheme – Wallet schema for ACL scheme</p> <h2>DESCRIPTION</h2>
<p>This is a normalization table used to constrain the values in other tables. It contains the types of ACL schemes that Wallet will recognize, and the modules that govern each of those schemes.</p>
<p>By default it contains the following entries:</p>

<pre>  insert into acl_schemes (as_name, as_class)
      values ('krb5', 'Wallet::ACL::Krb5');
  insert into acl_schemes (as_name, as_class)
      values ('krb5-regex', 'Wallet::ACL::Krb5::Regex');
  insert into acl_schemes (as_name, as_class)
      values ('ldap-attr', 'Wallet::ACL::LDAP::Attribute');
  insert into acl_schemes (as_name, as_class)
      values ('ldap-attr-root', 'Wallet::ACL::LDAP::Attribute::Root');
  insert into acl_schemes (as_name, as_class)
      values ('nested', 'Wallet::ACL::Nested');
  insert into acl_schemes (as_name, as_class)
      values ('netdb', 'Wallet::ACL::NetDB');
  insert into acl_schemes (as_name, as_class)
      values ('netdb-root', 'Wallet::ACL::NetDB::Root');
</pre>
<p>If you have extended the wallet to support additional ACL schemes, you will want to add additional rows to this table mapping those schemes to Perl classes that implement the ACL verifier APIs.</p> <h2>ACCESSORS</h2> <h3>as_name</h3>
<pre>  data_type: 'varchar'
  is_nullable: 0
  size: 32
</pre> <h3>as_class</h3>
<pre>  data_type: 'varchar'
  is_nullable: 1
  size: 64
</pre>
