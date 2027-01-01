---
title: "al_android_get_jni_env(3)"
name: "al_android_get_jni_env"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_android_get_jni_env/"
description: "al_android_get_jni_env – Allegro 5 API"
---

<p>al_android_get_jni_env – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_android.h&gt;
JNIEnv *al_android_get_jni_env(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the Android JNI environment used by Allegro to call into Java. As a convenience this function provides it to the user so there is no need to obtain it yourself.</p>
<p>For example if you have a Java method “void send(String message)” in your activity class, you could call it like this from C code:</p>
<dl> 
 
<dd> <pre>JNIEnv * env = al_android_get_jni_env();
jclass class_id = (* env)-&gt;GetObjectClass(env, al_android_get_activity());
jmethodID method_id = (* env)-&gt;GetMethodID(env, class_id, &quot;send&quot;,
    &quot;(Ljava/lang/String;)V&quot;);
jstring jdata = (* env)-&gt;NewStringUTF(env, &quot;Hello Java!&quot;);
(* env)-&gt;CallVoidMethod(env, al_android_get_activity(), method_id, jdata);
(* env)-&gt;DeleteLocalRef(env, jdata);
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.2</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p>
