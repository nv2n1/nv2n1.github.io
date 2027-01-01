---
title: "Lintian::Relation(3)"
name: "lintian-relation"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-relation/"
description: "Lintian::Relation – Lintian operations on dependencies and relationships"
---

<p>Lintian::Relation – Lintian operations on dependencies and relationships</p> <h2>SYNOPSIS</h2>
<pre><code>    my $depends = Lintian::Relation-&gt;new('foo | bar, baz');
    print encode_utf8("yes\n") if $depends-&gt;satisfies('baz');
    print encode_utf8("no\n") if $depends-&gt;satisfies('foo');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for parsing and evaluating package relationship fields such as Depends and Recommends for binary packages and Build-Depends for source packages. It parses a relationship into an internal format and can then answer questions such as &quot;does this dependency require that a given package be installed&quot; or &quot;is this relationship a superset of another relationship.&quot;</p>
<p>A dependency line is viewed as a predicate formula. The comma separator means &quot;and&quot;, and the alternatives separator means &quot;or&quot;. A bare package name is the predicate &quot;a package of this name is available&quot;. A package name with a version clause is the predicate &quot;a package of this name that satisfies this version clause is available.&quot; Architecture restrictions, as specified in Policy for build dependencies, are supported and also checked in the implication logic unless the <b>new_norestriction()</b> constructor is used. With that constructor, architecture restrictions are ignored.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>trunk</dt> 
 
<dt>load (RELATION)</dt> 
<dd>Creates a new Lintian::Relation object corresponding to the parsed relationship RELATION. This object can then be used to ask questions about that relationship. RELATION may be &quot;undef&quot; or the empty string, in which case the returned Lintian::Relation object is empty (always satisfied).</dd> 
<dt>load_norestriction (RELATION)</dt> 
<dd>Creates a new Lintian::Relation object corresponding to the parsed relationship RELATION, ignoring architecture restrictions and restriction lists. This should be used in cases where we only care if a dependency is present in some cases and we don't want to require that the architectures match (such as when checking for proper build dependencies, since if there are architecture constraints the maintainer is doing something beyond Lintian's ability to analyze) or that the restrictions list match (Lintian can't handle dependency implications with build profiles yet). RELATION may be &quot;undef&quot; or the empty string, in which case the returned Lintian::Relation object is empty (always satisfied).</dd> 
<dt>logical_and(RELATION, ...)</dt> 
<dd>Creates a new Lintian::Relation object produced by AND'ing all the relations together. Semantically it is the similar to:  <pre> Lintian::Relation-&gt;new (join (', ', @relations))
    </pre> <p>Except it can avoid some overhead and it works if some of the elements are Lintian::Relation objects already.</p> </dd> 
<dt><b>redundancies()</b></dt> 
<dd>Returns a list of duplicated elements within the relation object. Each element of the returned list will be a reference to an anonymous array holding a set of relations considered redundancies of each other. Two relations are considered redundancies if one satisfies the other, meaning that if one relationship is satisfied, the other is necessarily satisfied. This relationship does not have to be commutative: the opposite implication may not hold.</dd> 
<dt>restriction_less</dt> 
<dd>Returns a restriction-less variant of this relation.</dd> 
<dt>satisfies(RELATION)</dt> 
<dd>Returns true if the relationship satisfies RELATION, meaning that if the Lintian::Relation object is satisfied, RELATION will always be satisfied. RELATION may be either a string or another Lintian::Relation object. <p>By default, architecture restrictions are honored in RELATION if it is a string. If architecture restrictions should be ignored in RELATION, create a Lintian::Relation object with <b>new_norestriction()</b> and pass that in as RELATION instead of the string.</p> </dd> 
<dt>implies_array</dt> 
 
<dt>satisfies_inverse(RELATION)</dt> 
<dd>Returns true if the relationship satisfies that RELATION is certainly false, meaning that if the Lintian::Relation object is satisfied, RELATION cannot be satisfied. RELATION may be either a string or another Lintian::Relation object. <p>As with <b>satisfies()</b>, by default, architecture restrictions are honored in RELATION if it is a string. If architecture restrictions should be ignored in RELATION, create a Lintian::Relation object with <b>new_norestriction()</b> and pass that in as RELATION instead of the string.</p> </dd> 
<dt>implies_array_inverse</dt> 
 
<dt>to_string</dt> 
<dd>Returns the textual form of a relationship. This converts the internal form back into the textual representation and returns that, not the original argument, so the spacing is standardized. Returns undef on internal failures (such as an object in an unexpected format).</dd> 
<dt>matches (REGEX[, WHAT])</dt> 
<dd>Check if one of the predicates in this relation matches REGEX. WHAT determines what is tested against REGEX and if not given, defaults to VISIT_PRED_NAME. <p>This method will return a truth value if REGEX matches at least one predicate or clause (as defined by the WHAT parameter - see below).</p> <p>NOTE: Often &quot;satisfies&quot; (or &quot;satisfies_inverse&quot;) is a better choice than this method. This method should generally only be used when checking for a &quot;pattern&quot; package (e.g. phpapi-[\d\w+]+).</p> <p>WHAT can be one of:</p> </dd>
</dl> <dl> 
<dt>VISIT_PRED_NAME</dt> 
<dd>Match REGEX against the package name in each predicate (i.e. version and architecture constrains are ignored). Each predicate is tested in isolation. As an example:  <pre> my $rel = Lintian::Relation-&gt;new ('somepkg | pkg-0 (&gt;= 1)');
 # Will match (version is ignored)
 $rel-&gt;matches (qr/^pkg-\d$/, VISIT_PRED_NAME);
    </pre> </dd> 
<dt>VISIT_PRED_FULL</dt> 
<dd>Match REGEX against the full (normalized) predicate (i.e. including version and architecture). Each predicate is tested in isolation. As an example:  <pre> my $vrel = Lintian::Relation-&gt;new ('somepkg | pkg-0 (&gt;= 1)');
 my $uvrel = Lintian::Relation-&gt;new ('somepkg | pkg-0');
 # Will NOT match (does not match with version)
 $vrel-&gt;matches (qr/^pkg-\d$/, VISIT_PRED_FULL);
 # Will match (this relation does not have a version)
 $uvrel-&gt;matches (qr/^pkg-\d$/, VISIT_PRED_FULL);
 # Will match (but only because there is a version)
 $vrel-&gt;matches (qr/^pkg-\d \(.*\)$/, VISIT_PRED_FULL);
 # Will NOT match (there is no version in the relation)
 $uvrel-&gt;matches (qr/^pkg-\d  \(.*\)$/, VISIT_PRED_FULL);
    </pre> </dd> 
<dt>VISIT_OR_CLAUSE_FULL</dt> 
<dd>Match REGEX against the full (normalized) OR clause. Each predicate will have both version and architecture constrains present. As an example:  <pre> my $vpred = Lintian::Relation-&gt;new ('pkg-0 (&gt;= 1)');
 my $orrel = Lintian::Relation-&gt;new ('somepkg | pkg-0 (&gt;= 1)');
 my $rorrel = Lintian::Relation-&gt;new ('pkg-0 (&gt;= 1) | somepkg');
 # Will match
 $vrel-&gt;matches (qr/^pkg-\d(?: \([^\)]\))?$/, VISIT_OR_CLAUSE_FULL);
 # These Will NOT match (does not match the &quot;|&quot; and the &quot;somepkg&quot; part)
 $orrel-&gt;matches (qr/^pkg-\d(?: \([^\)]\))?$/, VISIT_OR_CLAUSE_FULL);
 $rorrel-&gt;matches (qr/^pkg-\d(?: \([^\)]\))?$/, VISIT_OR_CLAUSE_FULL);
    </pre> </dd>
</dl> 
<dl> 
<dt>equals</dt> 
<dd>Same for full-string matches. Satisfies the perlcritic policy RegularExpressions::ProhibitFixedStringMatches.</dd> 
<dt>visit (CODE[, FLAGS])</dt> 
<dd>Visit clauses or predicates of this relation. Each clause or predicate is passed to CODE as first argument and will be available as $_. <p>The optional bitmask parameter, FLAGS, can be used to control what is visited and such. If FLAGS is not given, it defaults to VISIT_PRED_NAME. The possible values of FLAGS are:</p> </dd>
</dl> <dl> 
<dt>VISIT_PRED_NAME</dt> 
<dd>The package name in each predicate is visited, but the version and architecture part(s) are left out (if any).</dd> 
<dt>VISIT_PRED_FULL</dt> 
<dd>The full predicates are visited in turn. The predicate will be normalized (by &quot;to_string&quot;).</dd> 
<dt>VISIT_OR_CLAUSE_FULL</dt> 
<dd>CODE will be passed the full OR clauses of this relation. The clauses will be normalized (by &quot;to_string&quot;) <p>Note: It will not visit the underlying predicates in the clause.</p> </dd> 
<dt>VISIT_STOP_FIRST_MATCH</dt> 
<dd>Stop the visits the first time CODE returns a truth value. This is similar to first, except visit will return the value returned by CODE.</dd>
</dl> <p>Except where a given flag specifies otherwise, the return value of visit is last value returned by CODE (or &quot;undef&quot; for the empty relation).</p> <dl> 
<dt>is_empty</dt> 
<dd>Returns a truth value if this relation is empty (i.e. it contains no predicates).</dd> 
<dt>unparsable_predicates</dt> 
<dd>Returns a list of predicates that were unparsable. <p>They are returned in the original textual representation and are also sorted by said representation.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
