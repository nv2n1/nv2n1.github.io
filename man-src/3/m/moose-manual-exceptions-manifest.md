---
title: "Moose::Manual::Exceptions::Manifest(3)"
name: "moose-manual-exceptions-manifest"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-exceptions-manifest/"
description: "Moose::Manual::Exceptions::Manifest – Moose's Exception Types"
---

<p>Moose::Manual::Exceptions::Manifest – Moose's Exception Types</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This document contains a manifest of all the exception classes that are thrown as Moose internal errors.</p> <h2>COMMON ELEMENTS</h2>
<p>Unless otherwise stated, all classes are subclasses of Moose::Exception.</p>
<p>Similarly, all classes provide the following attribute reader methods:</p> <h3>$exception-&gt;message</h3>
<p>This method returns the error message for the exception.</p> <h3>$exception-&gt;trace</h3>
<p>This method returns a Devel::StackTrace object.</p> <h2>EXCEPTION CLASSES</h2>
<p>Moose ships with the following exception classes:</p> <h3>Moose::Exception::AccessorMustReadWrite</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::AddParameterizableTypeTakesParameterizableType</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::AddRoleTakesAMooseMetaRoleInstance</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>role_to_be_added()</b></li>
</ul> <h3>Moose::Exception::AddRoleToARoleTakesAMooseMetaRole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>role_to_be_added()</b></li>
</ul> <h3>Moose::Exception::ApplyTakesABlessedInstance</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>param()</b></li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::AttachToClassNeedsAClassMOPClassInstanceOrASubclass</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>class()</b></li>
</ul> <h3>Moose::Exception::AttributeConflictInRoles</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>second_role_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::AttributeConflictInSummation</h3>
<p>This class consumes the Moose::Exception::Role::AttributeName and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>second_role_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::AttributeExtensionIsNotSupportedInRoles</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::AttributeIsRequired</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_init_arg()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching attribute instance:</p>  <pre>    my $class = Moose::Util::find_meta( $exception-&gt;class_name );
    my $attribute = $class-&gt;get_attribute( $exception-&gt;attribute_name );
    </pre> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::AttributeMustBeAnClassMOPMixinAttributeCoreOrSubclass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b></li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li>
</ul> <h3>Moose::Exception::AttributeNamesDoNotMatch</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::AttributeValueIsNotAnObject</h3>
<p>This class consumes the Moose::Exception::Role::Attribute and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>given_value()</b></li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method::Delegation object.</p> </li>
</ul> <h3>Moose::Exception::AttributeValueIsNotDefined</h3>
<p>This class consumes the Moose::Exception::Role::Attribute and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method::Delegation object.</p> </li>
</ul> <h3>Moose::Exception::AutoDeRefNeedsArrayRefOrHashRef</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::BadOptionFormat</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>option_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>option_value()</b></li>
</ul> <h3>Moose::Exception::BothBuilderAndDefaultAreNotAllowed</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::BuilderDoesNotExist</h3>
<p>This class consumes the Moose::Exception::Role::Attribute and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::BuilderMethodNotSupportedForAttribute</h3>
<p>This class consumes the Moose::Exception::Role::Attribute and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::BuilderMethodNotSupportedForInlineAttribute</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>builder()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::BuilderMustBeAMethodName</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CallingMethodOnAnImmutableInstance</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::CallingReadOnlyMethodOnAnImmutableInstance</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::CanExtendOnlyClasses</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::CanOnlyConsumeRole</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::CanOnlyWrapBlessedCode</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>code()</b></li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CanReblessOnlyIntoASubclass</h3>
<p>This class consumes the Moose::Exception::Role::Class, Moose::Exception::Role::Instance, Moose::Exception::Role::InstanceClass, and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>instance_class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CanReblessOnlyIntoASuperclass</h3>
<p>This class consumes the Moose::Exception::Role::Class, Moose::Exception::Role::Instance, and Moose::Exception::Role::InstanceClass roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>instance_class()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CannotAddAdditionalTypeCoercionsToUnion</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_coercion_union_object()</b> <p>Returns a Moose::Meta::TypeCoercion::Union object.</p> </dd>
</dl> <h3>Moose::Exception::CannotAddAsAnAttributeToARole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotApplyBaseClassRolesToRole</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotAssignValueToReadOnlyAccessor</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::EitherAttributeOrAttributeName roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>value()</b></li>
</ul> <h3>Moose::Exception::CannotAugmentIfLocalMethodPresent</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Method roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method object.</p> </li>
</ul> <h3>Moose::Exception::CannotAugmentNoSuperMethod</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CannotAutoDerefWithoutIsa</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CannotAutoDereferenceTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::Attribute, Moose::Exception::Role::Instance, and Moose::Exception::Role::TypeConstraint roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotCalculateNativeType</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </dd>
</dl> <h3>Moose::Exception::CannotCallAnAbstractBaseMethod</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>package_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::CannotCallAnAbstractMethod</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::CannotCoerceAWeakRef</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CannotCoerceAttributeWhichHasNoCoercion</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions, Moose::Exception::Role::ParamsHash, and Moose::Exception::Role::TypeConstraint roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotCreateHigherOrderTypeWithoutATypeParameter</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::CannotCreateMethodAliasLocalMethodIsPresent</h3>
<p>This class consumes the Moose::Exception::Role::Method and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>aliased_method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method object.</p> </li> <li>$exception-&gt;<b>role_being_applied_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotCreateMethodAliasLocalMethodIsPresentInClass</h3>
<p>This class consumes the Moose::Exception::Role::Class, Moose::Exception::Role::Method, and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>aliased_method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method object.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotDelegateLocalMethodIsPresent</h3>
<p>This class consumes the Moose::Exception::Role::Attribute and Moose::Exception::Role::Method roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method object.</p> </li>
</ul> <h3>Moose::Exception::CannotDelegateWithoutIsa</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </dd>
</dl> <h3>Moose::Exception::CannotFindDelegateMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </dd>
</dl> <h3>Moose::Exception::CannotFindType</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::CannotFindTypeGivenToMatchOnType</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>action()</b></li> <li>$exception-&gt;<b>to_match()</b></li> <li>$exception-&gt;<b>type()</b></li>
</ul> <h3>Moose::Exception::CannotFixMetaclassCompatibility</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>metaclass_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>superclass()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::CannotGenerateInlineConstraint</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>parameterizable_type_object_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching parameterizable type constraint(Moose::Meta::TypeConstraint::Parameterizable):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li> <li>$exception-&gt;<b>value()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CannotInitializeMooseMetaRoleComposite</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>args()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>old_meta()</b></li> <li>$exception-&gt;<b>role_composite()</b> <p>Returns a Moose::Meta::Role::Composite object.</p> </li>
</ul> <h3>Moose::Exception::CannotInlineTypeConstraintCheck</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::CannotLocatePackageInINC</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>INC()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>metaclass_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>possible_packages()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>type()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CannotMakeMetaclassCompatible</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>superclass_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CannotOverrideALocalMethod</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::CannotOverrideBodyOfMetaMethods</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CannotOverrideLocalMethodIsPresent</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Method roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>method()</b> <p>Returns a Moose::Meta::Method object.</p> </li>
</ul> <h3>Moose::Exception::CannotOverrideNoSuperMethod</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CannotRegisterUnnamedTypeConstraint</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::CannotUseLazyBuildAndDefaultSimultaneously</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CircularReferenceInAlso</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>also_parameter()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>stack()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::ClassDoesNotHaveInitMeta</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>traits()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::ClassDoesTheExcludedRole</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>excluded_role_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::ClassNamesDoNotMatch</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Class::MOP::Class object.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CloneObjectExpectsAnInstanceOfMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b></li>
</ul> <h3>Moose::Exception::CodeBlockMustBeACodeRef</h3>
<p>This class consumes the Moose::Exception::Role::Instance and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CoercingWithoutCoercions</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::CoercionAlreadyExists</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>constraint_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::CoercionNeedsTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::ConflictDetectedInCheckRoleExclusions</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>excluded_role_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::ConflictDetectedInCheckRoleExclusionsInToClass</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::ConstructClassInstanceTakesPackageName</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::CouldNotCreateMethod</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>error()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>option_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>option_value()</b></li>
</ul> <h3>Moose::Exception::CouldNotCreateWriter</h3>
<p>This class consumes the Moose::Exception::Role::EitherAttributeOrAttributeName and Moose::Exception::Role::Instance roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>error()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CouldNotEvalConstructor</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>constructor_method()</b> <p>Returns a Class::MOP::Method::Constructor object.</p> </li> <li>$exception-&gt;<b>error()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>source()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CouldNotEvalDestructor</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>error()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>method_destructor_object()</b> <p>Returns a Moose::Meta::Method::Destructor object.</p> </li> <li>$exception-&gt;<b>source()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CouldNotFindTypeConstraintToCoerceFrom</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>constraint_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::CouldNotGenerateInlineAttributeMethod</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>error()</b> <p>Returns a Moose::Exception|Str value.</p> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>option()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CouldNotLocateTypeConstraintForUnion</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::CouldNotParseType</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>position()</b> <p>Returns an Int value.</p> </li> <li>$exception-&gt;<b>type()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::CreateMOPClassTakesArrayRefOfAttributes</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreateMOPClass roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CreateMOPClassTakesArrayRefOfSuperclasses</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreateMOPClass roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CreateMOPClassTakesHashRefOfMethods</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreateMOPClass roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CreateTakesArrayRefOfRoles</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreate roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CreateTakesHashRefOfAttributes</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreate roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::CreateTakesHashRefOfMethods</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash and Moose::Exception::Role::RoleForCreate roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::DefaultToMatchOnTypeMustBeCodeRef</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>cases_to_be_matched()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>default_action()</b></li> <li>$exception-&gt;<b>to_match()</b></li>
</ul> <h3>Moose::Exception::DelegationToAClassWhichIsNotLoaded</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::DelegationToARoleWhichIsNotLoaded</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::DelegationToATypeWhichIsNotAClass</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </dd>
</dl> <h3>Moose::Exception::DoesRequiresRoleName</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::EnumCalledWithAnArrayRefAndAdditionalArgs</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>args()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>array()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::EnumValuesMustBeString</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>value()</b></li>
</ul> <h3>Moose::Exception::ExtendsMissingArgs</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::HandlesMustBeAHashRef</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>given_handles()</b></li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::IllegalInheritedOptions</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>illegal_options()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::IllegalMethodTypeToAddMethodModifier</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_or_object()</b></li> <li>$exception-&gt;<b>modifier_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::IncompatibleMetaclassOfSuperclass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_meta_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>superclass_meta_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>superclass_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::InitMetaRequiresClass</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </dd>
</dl> <h3>Moose::Exception::InitializeTakesUnBlessedPackageName</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>package_name()</b></dd>
</dl> <h3>Moose::Exception::InstanceBlessedIntoWrongClass</h3>
<p>This class consumes the Moose::Exception::Role::Class, Moose::Exception::Role::Instance, and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::InstanceMustBeABlessedReference</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b></li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::InvalidArgPassedToMooseUtilMetaRole</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>argument()</b></dd>
</dl> <h3>Moose::Exception::InvalidArgumentToMethod</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>argument()</b></li> <li>$exception-&gt;<b>argument_noun()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>ordinal()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>type_of_argument()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::InvalidArgumentsToTraitAliases</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>alias()</b></li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>package_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::InvalidBaseTypeGivenToCreateParameterizedTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::InvalidHandleValue</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>handle_value()</b></li> <li>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </li>
</ul> <h3>Moose::Exception::InvalidHasProvidedInARole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::InvalidNameForType</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::InvalidOverloadOperator</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>operator()</b> <p>Returns a Defined value.</p> </dd>
</dl> <h3>Moose::Exception::InvalidRoleApplication</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>application()</b></li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li>
</ul> <h3>Moose::Exception::InvalidTypeConstraint</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>registry_object()</b> <p>Returns a Moose::Meta::TypeConstraint::Registry object.</p> </li> <li>$exception-&gt;<b>type()</b></li>
</ul> <h3>Moose::Exception::InvalidTypeGivenToCreateParameterizedTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::InvalidValueForIs</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::IsaDoesNotDoTheRole</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::IsaLacksDoesMethod</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::LazyAttributeNeedsADefault</h3>
<p>This class consumes the Moose::Exception::Role::EitherAttributeOrAttributeName role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::Legacy</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::MOPAttributeNewNeedsAttributeName</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MatchActionMustBeACodeRef</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>action()</b></li> <li>$exception-&gt;<b>to_match()</b></li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::MessageParameterMustBeCodeRef</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MetaclassIsAClassNotASubclassOfGivenMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>metaclass()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MetaclassIsARoleNotASubclassOfGivenMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>metaclass()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::MetaclassIsNotASubclassOfGivenMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>metaclass()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MetaclassMustBeASubclassOfMooseMetaClass</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MetaclassMustBeASubclassOfMooseMetaRole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MetaclassMustBeDerivedFromClassMOPClass</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::MetaclassNotLoaded</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MetaclassTypeIncompatible</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>metaclass_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>superclass_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MethodExpectedAMetaclassObject</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>metaclass()</b></li>
</ul> <h3>Moose::Exception::MethodExpectsFewerArgs</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>maximum_args()</b> <p>Returns an Int value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MethodExpectsMoreArgs</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>minimum_args()</b> <p>Returns an Int value.</p> </li>
</ul> <h3>Moose::Exception::MethodModifierNeedsMethodName</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MethodNameConflictInRoles</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>conflict()</b> <p>Returns an ArrayRef[Moose::Meta::Role::Method::Conflicting] value.</p> </li>
</ul> <h3>Moose::Exception::MethodNameNotFoundInInheritanceHierarchy</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MethodNameNotGiven</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MustDefineAMethodName</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </dd>
</dl> <h3>Moose::Exception::MustDefineAnAttributeName</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MustDefineAnOverloadOperator</h3>
<p>This class consumes the Moose::Exception::Role::Instance role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>instance()</b> <p>Returns an Object value.</p> </dd>
</dl> <h3>Moose::Exception::MustHaveAtLeastOneValueToEnumerate</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustPassAHashOfOptions</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustPassAMooseMetaRoleInstanceOrSubclass</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role()</b></li>
</ul> <h3>Moose::Exception::MustPassAPackageNameOrAnExistingClassMOPPackageInstance</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b></li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustPassEvenNumberOfArguments</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>args()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::MustPassEvenNumberOfAttributeOptions</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>options()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::MustProvideANameForTheAttribute</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSpecifyAtleastOneMethod</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MustSpecifyAtleastOneRole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::MustSpecifyAtleastOneRoleToApplicant</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>applicant()</b></dd>
</dl> <h3>Moose::Exception::MustSupplyAClassMOPAttributeInstance</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyADelegateToMethod</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyAMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyAMooseMetaAttributeInstance</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyAnAccessorTypeToConstructWith</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyAnAttributeToConstructWith</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyArrayRefAsCurriedArguments</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::MustSupplyPackageNameAndName</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::NeedsTypeConstraintUnionForTypeCoercionUnion</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>type_coercion_union_object()</b> <p>Returns a Moose::Meta::TypeCoercion::Union object.</p> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::NeitherAttributeNorAttributeNameIsGiven</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::NeitherClassNorClassNameIsGiven</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::NeitherRoleNorRoleNameIsGiven</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::NeitherTypeNorTypeNameIsGiven</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::NoAttributeFoundInSuperClass</h3>
<p>This class consumes the Moose::Exception::Role::Class, Moose::Exception::Role::InvalidAttributeOptions, and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::NoBodyToInitializeInAnAbstractBaseClass</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>package_name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::NoCasesMatched</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>cases_to_be_matched()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>to_match()</b></li>
</ul> <h3>Moose::Exception::NoConstraintCheckForTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::NoDestructorClassSpecified</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::NoImmutableTraitSpecifiedForClass</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::NoParentGivenToSubtype</h3>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>name()</b> <p>Returns a Str value.</p> </dd>
</dl> <h3>Moose::Exception::OnlyInstancesCanBeCloned</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>instance()</b></li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::OperatorIsRequired</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::OverloadConflictInSummation</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>overloaded_op()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_application()</b> <p>Returns a Moose::Meta::Role::Application::RoleSummation object.</p> </li> <li>$exception-&gt;<b>role_names()</b></li> <li>$exception-&gt;<b>elements()</b> <p>This attribute is an ArrayRef containing role names, if you want metaobjects associated with these role names, then call method roles on the exception object.</p> </li>
</ul> <h3>Moose::Exception::OverloadRequiresAMetaClass</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverloadRequiresAMetaMethod</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverloadRequiresAMetaOverload</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverloadRequiresAMethodNameOrCoderef</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverloadRequiresAnOperator</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverloadRequiresNamesForCoderef</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::OverrideConflictInComposition</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_being_applied_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>two_overrides_found()</b> <p>Returns a Bool value.</p> </li>
</ul> <h3>Moose::Exception::OverrideConflictInSummation</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_application()</b> <p>Returns a Moose::Meta::Role::Application::RoleSummation object.</p> </li> <li>$exception-&gt;<b>role_names()</b></li> <li>$exception-&gt;<b>elements()</b> <p>This attribute is an ArrayRef containing role names, if you want metaobjects associated with these role names, then call method roles on the exception object.</p> </li> <li>$exception-&gt;<b>two_overrides_found()</b> <p>Returns a Bool value.</p> </li>
</ul> <h3>Moose::Exception::PackageDoesNotUseMooseExporter</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>is_loaded()</b> <p>Returns a Bool value.</p> </li> <li>$exception-&gt;<b>package()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::PackageNameAndNameParamsNotGivenToWrap</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>code()</b> <p>Returns a CodeRef value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::PackagesAndModulesAreNotCachable</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>is_module()</b> <p>Returns a Bool value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::ParameterIsNotSubtypeOfParent</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li> <li>$exception-&gt;<b>type_parameter()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::ReferencesAreNotAllowedAsDefault</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::RequiredAttributeLacksInitialization</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::RequiredAttributeNeedsADefault</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::RequiredMethodsImportedByClass</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>imported_method()</b> <p>Returns a Moose::Meta::Role::Method::Required object.</p> </li> <li>$exception-&gt;<b>missing_methods()</b> <p>Returns an ArrayRef[Moose::Meta::Role::Method::Required] value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::RequiredMethodsNotImplementedByClass</h3>
<p>This class consumes the Moose::Exception::Role::Class and Moose::Exception::Role::Role roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>missing_methods()</b> <p>Returns an ArrayRef[Moose::Meta::Role::Method::Required] value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::RoleDoesTheExcludedRole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>excluded_role_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>second_role_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::RoleExclusionConflict</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li> <li>$exception-&gt;<b>roles()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::RoleNameRequired</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::RoleNameRequiredForMooseMetaRole</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::RolesDoNotSupportAugment</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::RolesDoNotSupportExtends</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::RolesDoNotSupportInner</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::RolesDoNotSupportRegexReferencesForMethodModifiers</h3>
<p>This class consumes the Moose::Exception::Role::Role role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>modifier_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>role_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching the class's metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;role_name );
    </pre> </li>
</ul> <h3>Moose::Exception::RolesInCreateTakesAnArrayRef</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </dd>
</dl> <h3>Moose::Exception::RolesListMustBeInstancesOfMooseMetaRole</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>role()</b></li>
</ul> <h3>Moose::Exception::SingleParamsToNewMustBeHashRef</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::TriggerMustBeACodeRef</h3>
<p>This class consumes the Moose::Exception::Role::InvalidAttributeOptions and Moose::Exception::Role::ParamsHash roles.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::TypeConstraintCannotBeUsedForAParameterizableType</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>parent_type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;parent_type_name );
    </pre> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::TypeConstraintIsAlreadyCreated</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>package_defined_in()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </li>
</ul> <h3>Moose::Exception::TypeParameterMustBeMooseMetaType</h3>
<p>This class consumes the Moose::Exception::Role::TypeConstraint role.</p>
<p>This class has the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>$exception-&gt;<b>type_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching type constraint(Moose::Meta::TypeConstraint):</p>  <pre>    my $type_constraint =  Moose::Util::TypeConstraints::find_type_constraint( $exception-&gt;type_name );
    </pre> </dd>
</dl> <h3>Moose::Exception::UnableToCanonicalizeHandles</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>handles()</b></li>
</ul> <h3>Moose::Exception::UnableToCanonicalizeNonRolePackage</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>handles()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::UnableToRecognizeDelegateMetaclass</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>delegate_metaclass()</b></li>
</ul> <h3>Moose::Exception::UndefinedHashKeysPassedToMethod</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>hash_keys()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>method_name()</b> <p>Returns a Str value.</p> </li>
</ul> <h3>Moose::Exception::UnionCalledWithAnArrayRefAndAdditionalArgs</h3>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>args()</b> <p>Returns an ArrayRef value.</p> </li> <li>$exception-&gt;<b>array()</b> <p>Returns an ArrayRef value.</p> </li>
</ul> <h3>Moose::Exception::UnionTakesAtleastTwoTypeNames</h3>
<p>This class has no attributes except for &quot;message&quot; and trace().</p> <h3>Moose::Exception::ValidationFailedForInlineTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::Class role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>class_name()</b> <p>Returns a Str value.</p> <p>This attribute can be used for fetching metaclass instance:</p>  <pre>    my $metaclass_instance = Moose::Util::find_meta( $exception-&gt;class_name );
    </pre> </li> <li>$exception-&gt;<b>new_member()</b> <p>Returns a Bool value.</p> </li> <li>$exception-&gt;<b>type_constraint_message()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>value()</b></li>
</ul> <h3>Moose::Exception::ValidationFailedForTypeConstraint</h3>
<p>This class consumes the Moose::Exception::Role::Attribute role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute()</b> <p>Returns a Class::MOP::Attribute object.</p> </li> <li>$exception-&gt;<b>type()</b> <p>Returns a Moose::Util::TypeConstraints value.</p> </li> <li>$exception-&gt;<b>value()</b></li>
</ul> <h3>Moose::Exception::WrapTakesACodeRefToBless</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>class()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>code()</b></li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li>
</ul> <h3>Moose::Exception::WrongTypeConstraintGiven</h3>
<p>This class consumes the Moose::Exception::Role::ParamsHash role.</p>
<p>This class has the following methods:</p>
<ul> <li>$exception-&gt;<b>attribute_name()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>given_type()</b> <p>Returns a Str value.</p> </li> <li>$exception-&gt;<b>params()</b> <p>Returns a HashRef value.</p> </li> <li>$exception-&gt;<b>required_type()</b> <p>Returns a Str value.</p> </li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
