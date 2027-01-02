---
title: "UR::Context::Transaction(3)"
name: "ur-context-transaction"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-context-transaction/"
description: "UR::Context::Transaction – API for software transactions"
---

<p>UR::Context::Transaction – API for software transactions</p> <h2>SYNOPSIS</h2>
<pre><code>  my $o = Some::Obj-&gt;create(foo =&gt; 1);
  print "o's foo is ",$o-&gt;foo,"\n";  # prints 1
  my $t = UR::Context::Transaction-&gt;begin();
  $o-&gt;foo(4);
  print "In transaction, o's foo is ",$o-&gt;foo,"\n";  # prints 4
  if (&amp;should_we_commit()) {
      $t-&gt;commit();
      print "Transaction committed, o's foo is ",$o-&gt;foo,"\n";  # prints 4
  } else {
      $t-&gt;rollback();
      print "Transaction rollback, o's foo is ",$o-&gt;foo,"\n";  # prints 1
  }</code></pre><h2>DESCRIPTION</h2>
<p>UR::Context::Transaction instances represent in-memory transactions as a diff of the contents of the object cache in the Process context. Transactions are nestable. Their instances exist in the object cache and are subject to the same scoping rules as other UR-based objects, meaning that they do not disappear mearly because the lexical variable they're assigned to goes out of scope. They must be explicitly disposed of via the commit or rollback methods.</p> <h2>INHERITANCE</h2>
<p>UR::Context::Transaction is a subclass of UR::Context</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>begin</dt> 
<dd> <pre>  $t = UR::Context::Transaction-&gt;begin();
    </pre> <p>Creates a new software transaction context to track changes to UR-based objects. As all activity to objects occurs in some kind of transaction context, the newly created transaction exists within whatever context was current before the call to <b>begin()</b>.</p>  <pre>  $t = UR::Context::Transaction-&gt;begin(commit_validator =&gt; sub { ... });
    </pre> <p>A validation function may be assigned with the &quot;commit_validator&quot; property. When the transaction is committed, this function is called. The commit proceeds if this function returns a true value. The default function, &quot;changes_can_be_saved&quot; requires that all objects changed within the transaction be valid, ie. that &quot;$obj-&quot;__errors__()&gt; returns an empty list. The validation function is passed one argument: the transaction object being committed.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>commit</dt> 
<dd> <pre>  $t-&gt;commit();
    </pre> <p>Causes all objects with changes to save those changes back to the underlying context.</p> <p>If the validation function (specified with the &quot;commit_validator&quot; param when the transaction was created with begin()) returns false, the changes are not committed to the encompassing context, commit() returns false and this transaction remains in effect.</p> <p>Returns true if all the transaction's changes are committed to the encompassing Context. This transaction object then becomes invalid, and its state will be 'committed'.</p> </dd> 
<dt>rollback</dt> 
<dd> <pre>  $t-&gt;rollback();
    </pre> <p>Causes all objects with changes to have those changes reverted to their state when the transaction began. Classes with properties whose meta-property is_transactional =&gt; 0 are not tracked within a transaction and will not be reverted.</p> <p>After rollback(), this transaction becomes invalid, and the object will become a UR::DeletedRef.</p> </dd> 
<dt>delete</dt> 
<dd> <pre>  $t-&gt;delete();
    </pre> <p><b>delete()</b> is a synomym for rollback</p> </dd> 
<dt>has_changes</dt> 
<dd> <pre>  $bool = $t-&gt;has_changes();
    </pre> <p>Returns true if any UR-based objects have changes within the transaction.</p> </dd> 
<dt>get_changes</dt> 
<dd> <pre>  @changes = $t-&gt;get_changes();
    </pre> <p>Return a list or UR::Change objects representing changes within the transaction.</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>eval</dt> 
<dd> <pre>  UR::Context::Transaction::eval BLOCK
    </pre> <p>Executes the BLOCK (with no arguments) wrapped by a software transaction and a CORE::eval. If the BLOCK dies then the exception is caught and the software transaction is rolled back.</p> </dd> 
<dt>do</dt> 
<dd> <pre>  UR::Context::Transaction::do BLOCK
    </pre> <p>Executes the BLOCK (with no arguments) wrapped by a software transaction and a CORE::eval. If the BLOCK returns a true value and does not die then the software transaction is committed. If the BLOCK returns false or dies then the software transaction is rolled back.</p> <p>If the BLOCK throws an exception, it will be caught, the software transaction rolled back, and the exception will be re-thrown with <b>die()</b>.</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>This module can export constants that match the valid values of the &quot;state&quot; property: TRANSACTION_STATE_OPEN and TRANSACTION_STATE_COMMITTED</p> <h2>SEE ALSO</h2>
<p>UR::Context</p>
