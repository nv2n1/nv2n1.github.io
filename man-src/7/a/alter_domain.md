---
title: "alter_domain(7)"
name: "alter_domain"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_domain/"
description: "alter_domain – change the definition of a domain"
---

<p>ALTER_DOMAIN – change the definition of a domain</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER DOMAIN name
    { SET DEFAULT expression | DROP DEFAULT }
ALTER DOMAIN name
    { SET | DROP } NOT NULL
ALTER DOMAIN name
    ADD domain_constraint [ NOT VALID ]
ALTER DOMAIN name
    DROP CONSTRAINT [ IF EXISTS ] constraint_name [ RESTRICT | CASCADE ]
ALTER DOMAIN name
     RENAME CONSTRAINT constraint_name TO new_constraint_name
ALTER DOMAIN name
    VALIDATE CONSTRAINT constraint_name
ALTER DOMAIN name
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER DOMAIN name
    RENAME TO new_name
ALTER DOMAIN name
    SET SCHEMA new_schema
where domain_constraint is:
[ CONSTRAINT constraint_name ]
{ NOT NULL | CHECK (expression) }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER DOMAIN</b> changes the definition of an existing domain. There are several sub-forms:</p>
<p>SET/DROP DEFAULT</p>
<p>These forms set or remove the default value for a domain. Note that defaults only apply to subsequent <b>INSERT</b> commands; they do not affect rows already in a table using the domain.</p>
<p>SET/DROP NOT NULL</p>
<p>These forms change whether a domain is marked to allow NULL values or to reject NULL values. You can only SET NOT NULL when the columns using the domain contain no null values.</p>
<p>ADD <i>domain_constraint</i> [ NOT VALID ]</p>
<p>This form adds a new constraint to a domain. When a new constraint is added to a domain, all columns using that domain will be checked against the newly added constraint. These checks can be suppressed by adding the new constraint using the NOT VALID option; the constraint can later be made valid using <b>ALTER DOMAIN ... VALIDATE CONSTRAINT</b>. Newly inserted or updated rows are always checked against all constraints, even those marked NOT VALID. NOT VALID is only accepted for CHECK constraints.</p>
<p>DROP CONSTRAINT [ IF EXISTS ]</p>
<p>This form drops constraints on a domain. If IF EXISTS is specified and the constraint does not exist, no error is thrown. In this case a notice is issued instead.</p>
<p>RENAME CONSTRAINT</p>
<p>This form changes the name of a constraint on a domain.</p>
<p>VALIDATE CONSTRAINT</p>
<p>This form validates a constraint previously added as NOT VALID, that is, it verifies that all values in table columns of the domain type satisfy the specified constraint.</p>
<p>OWNER</p>
<p>This form changes the owner of the domain to the specified user.</p>
<p>RENAME</p>
<p>This form changes the name of the domain.</p>
<p>SET SCHEMA</p>
<p>This form changes the schema of the domain. Any constraints associated with the domain are moved into the new schema as well.</p>
<p>You must own the domain to use <b>ALTER DOMAIN</b>. To change the schema of a domain, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the domain's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the domain. However, a superuser can alter ownership of any domain anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (possibly schema-qualified) of an existing domain to alter.</p>
<p><i>domain_constraint</i></p>
<p>New domain constraint for the domain.</p>
<p><i>constraint_name</i></p>
<p>Name of an existing constraint to drop or rename.</p>
<p>NOT VALID</p>
<p>Do not verify existing stored data for constraint validity.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the constraint, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the constraint if there are any dependent objects. This is the default behavior.</p>
<p><i>new_name</i></p>
<p>The new name for the domain.</p>
<p><i>new_constraint_name</i></p>
<p>The new name for the constraint.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the domain.</p>
<p><i>new_schema</i></p>
<p>The new schema for the domain.</p> <h2>NOTES</h2>
<p>Although <b>ALTER DOMAIN ADD CONSTRAINT</b> attempts to verify that existing stored data satisfies the new constraint, this check is not bulletproof, because the command cannot “see” table rows that are newly inserted or updated and not yet committed. If there is a hazard that concurrent operations might insert bad data, the way to proceed is to add the constraint using the NOT VALID option, commit that command, wait until all transactions started before that commit have finished, and then issue <b>ALTER DOMAIN VALIDATE CONSTRAINT</b> to search for data violating the constraint. This method is reliable because once the constraint is committed, all new transactions are guaranteed to enforce it against new values of the domain type.</p>
<p>Currently, <b>ALTER DOMAIN ADD CONSTRAINT</b>, <b>ALTER DOMAIN VALIDATE CONSTRAINT</b>, and <b>ALTER DOMAIN SET NOT NULL</b> will fail if the named domain or any derived domain is used within a container-type column (a composite, array, or range column) in any table in the database. They should eventually be improved to be able to verify the new constraint for such nested values.</p> <h2>EXAMPLES</h2>
<p>To add a NOT NULL constraint to a domain:</p>
 <pre>ALTER DOMAIN zipcode SET NOT NULL;</pre> <p>To remove a NOT NULL constraint from a domain:</p>
 <pre>ALTER DOMAIN zipcode DROP NOT NULL;</pre> <p>To add a check constraint to a domain:</p>
 <pre>ALTER DOMAIN zipcode ADD CONSTRAINT zipchk CHECK (char_length(VALUE) = 5);</pre> <p>To remove a check constraint from a domain:</p>
 <pre>ALTER DOMAIN zipcode DROP CONSTRAINT zipchk;</pre> <p>To rename a check constraint on a domain:</p>
 <pre>ALTER DOMAIN zipcode RENAME CONSTRAINT zipchk TO zip_check;</pre> <p>To move the domain into a different schema:</p>
 <pre>ALTER DOMAIN zipcode SET SCHEMA customers;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER DOMAIN</b> conforms to the SQL standard, except for the OWNER, RENAME, SET SCHEMA, and VALIDATE CONSTRAINT variants, which are PostgreSQL extensions. The NOT VALID clause of the ADD CONSTRAINT variant is also a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE DOMAIN (<b><a href="/docs/linux/man/7-create_domain/">CREATE_DOMAIN</a></b>(7)), DROP DOMAIN (<b><a href="/docs/linux/man/7-drop_domain/">DROP_DOMAIN</a></b>(7))</p>
