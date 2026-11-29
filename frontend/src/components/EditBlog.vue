<template>
  <section class="page-shell">
    <header class="page-heading"><h1 class="page-title">Edit post</h1></header>
    <form class="panel editor-form" @submit.prevent="updatePost">
      <div>
        <label for="title">Title</label>
        <input id="title" v-model="title" class="field" type="text" required />
      </div>
      <div>
        <label for="content">Content</label>
        <textarea id="content" v-model="content" class="field" rows="14" placeholder="Markdown is supported." required />
      </div>
      <div class="form-actions">
        <button type="submit" class="lab-button">Save changes</button>
        <button type="button" class="lab-button secondary" @click="cancelEdit">Cancel</button>
        <button type="button" class="lab-button secondary danger" @click="deletePost">Delete</button>
      </div>
    </form>
    <p v-if="successMessage" role="status">{{ successMessage }} <RouterLink :to="'/blog/' + postId">View post</RouterLink></p>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute();
const router = useRouter();
const postId = route.params.id;

const title = ref('');
const content = ref('');
const successMessage = ref(null);

onMounted(async () => {
    try {
        const response = await fetch(`/api/posts/${postId}/`);
        if (!response.ok) throw new Error("Post not found");
        const post = await response.json();
        title.value = post.title;
        content.value = post.content;
    } catch (error) {
        console.error("Error fetching blog post:", error);
    }
});

const updatePost = async () => {
  try {
    const response = await fetch(`/api/posts/${postId}/`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title: title.value,
        content: content.value
      })
    });

    if (!response.ok) {
      throw new Error("Failed to update post");
    }

    successMessage.value = "Blog post updated!";
    setTimeout(() => router.push(`/blog/${postId}`), 2000);
  } catch (error) {
    console.error("Error updating blog post:", error);
  }
};

const deletePost = async () => {
  if (!confirm("Are you sure you want to delete this post?")) return;

  try {
    const response = await fetch(`/api/posts/${postId}/`, {
      method: 'DELETE',
    });

    if (response.ok) {
      router.push('/blog');
    } else {
      throw new Error("Failed to delete post");
    }
  } catch (error) {
    console.error("Error deleting blog post:", error);
  }
};

const cancelEdit = () => {
    router.push(`/blog/${postId}`);
};
</script>
