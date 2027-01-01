---
title: "ares_library_init_android(3)"
name: "ares_library_init_android"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_library_init_android/"
description: "ares_library_init_android – c-ares library Android initialization"
---

<p>ares_library_init_android – c-ares library Android initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_library_init_android(jobject connectivity_manager)
int ares_library_android_initialized();
void ares_library_init_jvm(JavaVM *jvm)</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ares_library_init_android(3)</i> function performs initializations internally required by the c-ares library when used on Android. This can take place anytime after <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i>. It must take place after <i>ares_library_init_jvm</i>. ares_library_init_android must be called before DNS resolution will work on Android 8 (Oreo) or newer when targetSdkVersion is set to 26+.</p>
<p>As of Android 8 (API level 26) getting DNS server information has becomei more restrictive and can only be accessed using the Connectivity Manager. It is necessary to pass the connectivity manager to c-ares via JNI. Also, the ACCESS_NETWORK_STATE permission must be present in the Android application.</p>
<p>Android older than 8 do not need to to be initialized as they are less restrictive. However, this is a run time not compile time limitation. Proper Android initialization should take place regardless of the targeted Android version.</p>
<p>Deinitialization will take place though <i><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a>(3)</i>.</p>
<p>The <b>ares_library_init_jvm</b> function allows the caller to register the JVM with c-ares. It's meant to be called during JNI_OnLoad because you're guaranteed to have the JVM in that function. The JVM is required in order to use the Connectivity Manager registered using <i>ares_library_init_android(3)</i>. This must be call before <i>ares_library_init_android(3)</i>.</p>
<p>The <b>ares_library_android_initialized</b> function can be used to check whether c-ares has been initialized for use with Android.</p> <h2>RETURN VALUES</h2>
<p>ARES_SUCCESS will be returned on success otherwise an error code will be returned.</p> <h2>THREAD SAFETY</h2>
<p><b>These init functions are not thread safe.</b> You have to call it once the program has started, but this call must be done before the program starts any other thread. This is required to avoid potential race conditions in library initialization, and also due to the fact these might call functions from other libraries that are thread unsafe, and could conflict with any other thread that is already using these other libraries.</p> <h2>JNI</h2>
<p>Accessing the Connectivity Manager though Java:</p>
<p>Register the <i>ares_library_android_init</i>.</p>
<pre>  static JNINativeMethod funcs[] = {
  { &quot;initialize_native&quot;,     &quot;(Landroid/net/ConnectivityManager;)I&quot;,
    (void *)&amp;ares_library_init_android}
  };
  JNIEXPORT jint JNICALL JNI_OnLoad(JavaVM *vm, void *reserved)
  {
    JNIEnv *env = NULL;
    jclass  cls = NULL;
    jint    res;
  
    if ((*vm)-&gt;GetEnv(vm, (void **)&amp;env, JNI_VERSION_1_6) != JNI_OK)
      return -1;
  
    cls = (*env)-&gt;FindClass(env, JNIT_CLASS);
    if (cls == NULL)
      return -1;
  
    res = (*env)-&gt;RegisterNatives(env, cls, funcs, sizeof(funcs)/sizeof(funcs[0]));
    if (res != 0)
      return -1;
  
    ares_library_init_jvm(vm);
    return JNI_VERSION_1_6;
  }</pre><p>Calling the registered function from Java:</p><pre>  public class MyObject {
    static {
      System.loadLibrary(&quot;cares&quot;);
    }
  
    private static native boolean initialize_native(ConnectivityManager
      connectivity_manager);
  
    public static boolean initialize(Context context) {
      initialize_native((ConnectivityManager)context.getSystemService(Context.CONNECTIVITY_SERVICE));
    }
  }</pre>
<p>Initializing the Connectivity Manager in JNI directly using an Android Context. It is assumed the JVM has already been registered through <i>JNI_OnLoad</i>.</p>
<pre>  void initialize(jobject android_context)
  {
    jclass obj_cls = jni_get_class(env, &quot;android/content/Context&quot;);
    jmethodID obj_mid = jni_get_method_id(env, obj_cls, &quot;getSystemService&quot;, &quot;(Ljava/lang/String;)Ljava/lang/Object;&quot;);
    jfieldID fid = (*env)-&gt;GetStaticFieldID(env, obj_cls, &quot;CONNECTIVITY_SERVICE&quot;, &quot;Ljava/lang/String;&quot;);
    jstring str = (*env)-&gt;GetStaticObjectField(env, obj_cls, fid);
    connectivity_manager = (*env)-&gt;CallObjectMethod(env, android_context, obj_mid, str);
    if (connectivity_manager == NULL)
      return;
    ares_library_init_android(connectivity_manager);
  }</pre> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.15.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a></b>(3),</p>
