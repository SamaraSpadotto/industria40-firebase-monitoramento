package com.example.nxtcontrole

import android.content.Intent
import android.os.Bundle
import android.view.View
import androidx.appcompat.app.AppCompatActivity

class MenuActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_menu)

        // Alterado de <Button> para <View>
        val btnEntrar = findViewById<View>(R.id.btnEntrar)

        btnEntrar.setOnClickListener {
            // Navega para a MainActivity
            val intent = Intent(this, MainActivity::class.java)
            startActivity(intent)
        }
    }
}