---
title: "JE::Scope(3)"
name: "je-scope"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-scope/"
description: "JE::Scope – JavaScript scope chain (what makes closures work)"
---

<p>JE::Scope – JavaScript scope chain (what makes closures work)</p> <h2>DESCRIPTION</h2>
<p>JavaScript code runs within an execution context which has a scope chain associated with it. This class implements this scope chain. When a variable is accessed the objects in the scope chain are searched till the variable is found.</p>
<p>A JE::Scope object can also be used as global (JE) object. Any methods it does not understand will be delegated to the object at the bottom of the stack (the far end of the chain), so that &quot;$scope-&gt;null&quot; means the same thing as &quot;$scope-&gt;[0]-&gt;null&quot;.</p>
<p>Objects of this class consist of a reference to an array, the elements of which are the objects in the chain (the first element being the global object). (Think of it as a stack.)</p> <h2>METHODS</h2>
<dl> 
<dt>find_var($name, $value)</dt> 
 
<dt>find_var($name)</dt> 
<dd>This method searches through the scope chain, starting at the end of the array, until it finds the variable named by the first argument. If the second argument is present, it sets the variable. It then returns an lvalue (a JE::LValue object) that references the variable.</dd> 
<dt>new_var($name, $value)</dt> 
 
<dt>new_var($name)</dt> 
<dd>This method creates (and optionally sets the value of) a new variable in the variable object (the same thing that JavaScript's &quot;var&quot; keyword does) and returns an lvalue. <p>The variable object is the first object in the scope chain (searching from the top of the stack) that is a call object, or &quot;$scope-&gt;[0]&quot; if no call object is found.</p> </dd>
</dl> <h2>CONSTRUCTOR</h2>
<p>None. Just bless an array reference. You should not need to do this because it is done for you by the &quot;JE&quot; and &quot;JE::Object::Function&quot; classes.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::LValue</dt> 
 
<dt>JE::Object::Function</dt> 

</dl>
